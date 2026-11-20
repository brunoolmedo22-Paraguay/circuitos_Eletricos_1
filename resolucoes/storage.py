"""Armazenamento persistente de arquivos (PDFs das resoluções e pareceres).

Três implementações com a mesma interface, para que a plataforma possa trocar
de provedor sem reescrever funcionalidades:

* :class:`SupabaseFileStore` — Supabase Storage (bucket **privado**), usado em
  produção. Os arquivos ficam fora do GitHub e sobrevivem a reinícios e deploys.
* :class:`DatabaseFileStore` — guarda os bytes no próprio PostgreSQL. Útil em
  provedores que só oferecem banco (Neon etc.), ao custo de consumir a cota do
  banco.
* :class:`LocalFileStore` — disco local. **Somente** para desenvolvimento,
  testes ou servidor próprio com disco persistente.

As chaves dos arquivos são sempre geradas pela aplicação; nenhuma URL pública é
exposta. O acesso passa pelas verificações de permissão da camada de serviços.
"""

from __future__ import annotations

import logging
import re
import threading
import time
from pathlib import Path
from typing import Callable, Protocol
from urllib.parse import quote

import sqlalchemy as sa

from . import db
from .errors import StorageFailure

log = logging.getLogger(__name__)

_KEY_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9_\-./]{0,280}$")


def _check_key(key: str) -> str:
    if not _KEY_RE.match(key) or ".." in key or key.startswith("/"):
        raise StorageFailure("Identificador de arquivo inválido.")
    return key


class FileStore(Protocol):
    name: str

    def put(self, key: str, data: bytes, content_type: str = "application/pdf") -> None: ...
    def get(self, key: str) -> bytes: ...
    def delete(self, key: str) -> None: ...
    def exists(self, key: str) -> bool: ...
    def healthcheck(self) -> None: ...


# --------------------------------------------------------------------------- #
class LocalFileStore:
    name = "local"

    def __init__(self, root: str | Path):
        self.root = Path(root)
        self.root.mkdir(parents=True, exist_ok=True)

    def _path(self, key: str) -> Path:
        return self.root / _check_key(key)

    def put(self, key, data, content_type="application/pdf"):
        path = self._path(key)
        path.parent.mkdir(parents=True, exist_ok=True)
        tmp = path.with_suffix(path.suffix + ".part")
        tmp.write_bytes(data)
        tmp.replace(path)  # gravação atômica: nunca deixa arquivo pela metade

    def get(self, key):
        path = self._path(key)
        if not path.exists():
            raise StorageFailure("O arquivo solicitado não foi encontrado no armazenamento.")
        return path.read_bytes()

    def delete(self, key):
        path = self._path(key)
        if path.exists():
            path.unlink()

    def exists(self, key):
        return self._path(key).exists()

    def healthcheck(self):
        self.root.mkdir(parents=True, exist_ok=True)


# --------------------------------------------------------------------------- #
_DB_FAIL = (
    "Não foi possível acessar o armazenamento de arquivos (código ARM-DB). "
    "Tente novamente em instantes; se persistir, avise a administração."
)


class DatabaseFileStore:
    name = "database"

    def __init__(self, engine: sa.Engine):
        self.engine = engine

    def put(self, key, data, content_type="application/pdf"):
        _check_key(key)
        try:
            with self.engine.begin() as conn:
                conn.execute(db.files.delete().where(db.files.c.key == key))
                conn.execute(
                    db.files.insert().values(
                        key=key, content=data, content_type=content_type, size=len(data), created_at=db.utcnow()
                    )
                )
        except sa.exc.SQLAlchemyError as exc:
            log.error("Falha ao gravar arquivo no banco (%s bytes): %s", len(data), _short(exc))
            raise StorageFailure(_DB_FAIL) from exc

    def get(self, key):
        _check_key(key)
        try:
            with self.engine.connect() as conn:
                row = conn.execute(sa.select(db.files.c.content).where(db.files.c.key == key)).first()
        except sa.exc.SQLAlchemyError as exc:
            log.error("Falha ao ler arquivo do banco: %s", _short(exc))
            raise StorageFailure(_DB_FAIL) from exc
        if row is None:
            raise StorageFailure("O arquivo solicitado não foi encontrado no armazenamento.")
        return bytes(row[0])

    def delete(self, key):
        _check_key(key)
        try:
            with self.engine.begin() as conn:
                conn.execute(db.files.delete().where(db.files.c.key == key))
        except sa.exc.SQLAlchemyError as exc:
            log.error("Falha ao remover arquivo do banco: %s", _short(exc))
            raise StorageFailure(_DB_FAIL) from exc

    def exists(self, key):
        _check_key(key)
        try:
            with self.engine.connect() as conn:
                return conn.execute(sa.select(db.files.c.key).where(db.files.c.key == key)).first() is not None
        except sa.exc.SQLAlchemyError as exc:
            log.error("Falha ao consultar arquivo no banco: %s", _short(exc))
            raise StorageFailure(_DB_FAIL) from exc

    def healthcheck(self):
        try:
            with self.engine.connect() as conn:
                conn.execute(sa.select(sa.func.count()).select_from(db.files))
        except sa.exc.SQLAlchemyError as exc:
            raise StorageFailure(f"Tabela de arquivos inacessível no banco ({type(exc).__name__}).") from exc


# --------------------------------------------------------------------------- #
def _short(exc: BaseException, limit: int = 300) -> str:
    """Resumo do erro para o log, sem dados sensíveis."""
    import requests

    if isinstance(exc, requests.exceptions.InvalidHeader):
        # A mensagem original repete o valor do cabeçalho (a chave secreta).
        return "InvalidHeader (cabeçalho com caractere inválido)"
    text = " ".join(str(exc).split())
    return f"{type(exc).__name__}: {text[:limit]}"


def normalize_supabase_url(url: str | None) -> str:
    """Aceita as variações comuns coladas no painel de segredos.

    ``abc.supabase.co``, ``https://abc.supabase.co/``, ``…/rest/v1`` e
    ``…/storage/v1`` resultam todos em ``https://abc.supabase.co``.
    """
    url = (url or "").strip().strip('"').strip("'").strip()
    if url and "://" not in url:
        url = "https://" + url
    url = url.rstrip("/")
    for suffix in ("/rest/v1", "/storage/v1", "/auth/v1", "/graphql/v1"):
        if url.lower().endswith(suffix):
            url = url[: -len(suffix)].rstrip("/")
    return url


# Respostas temporárias do Supabase/Cloudflare que valem nova tentativa.
_RETRY_STATUS = {408, 425, 429, 500, 502, 503, 504, 520, 522, 524}

_MSG_INDISPONIVEL = (
    "Não foi possível acessar o armazenamento de arquivos (código {code}). "
    "Tente novamente em instantes; se persistir, avise a administração."
)
_MSG_CREDENCIAL = (
    "O armazenamento de arquivos recusou a credencial do servidor (código {code}). "
    "Avise a administração: a chave do Supabase precisa ser atualizada nos segredos do app."
)
_MSG_BUCKET = (
    "O espaço de armazenamento dos PDFs não foi encontrado (código {code}). "
    "Avise a administração: confira o nome do bucket nos segredos do app."
)
_MSG_GRANDE = (
    "O arquivo é maior do que o limite aceito pelo armazenamento (código {code}). "
    "Reduza o tamanho do PDF (por exemplo, exportando as imagens em menor resolução) e envie novamente."
)
_MSG_TIPO = (
    "O armazenamento recusou o tipo deste arquivo (código {code}). "
    "Avise a administração: o bucket precisa aceitar application/pdf, image/png e image/jpeg."
)


class SupabaseFileStore:
    """Cliente mínimo da API REST do Supabase Storage (sem SDK adicional).

    Aceita tanto a chave secreta nova (``sb_secret_…``), enviada apenas no
    cabeçalho ``apikey``, quanto a chave legada ``service_role`` (JWT), enviada
    também em ``Authorization``. A chave só existe no servidor; o navegador do
    usuário nunca a recebe.

    A instância é compartilhada por todos os usuários (``st.cache_resource``),
    por isso cada thread usa a própria ``requests.Session``. Falhas temporárias
    de rede e respostas 5xx/429 são repetidas automaticamente.
    """

    name = "supabase"

    def __init__(
        self,
        url: str,
        key: str,
        bucket: str,
        *,
        session=None,
        timeout: float | tuple = (10.0, 60.0),
        retries: int = 3,
        backoff: float = 0.8,
    ):
        self.base = normalize_supabase_url(url) + "/storage/v1"
        self.bucket = (bucket or "").strip()
        self.timeout = timeout
        self.retries = max(1, int(retries))
        self.backoff = backoff
        # Chaves (JWT ou sb_secret_…) nunca têm espaços: remove quebras de linha
        # e aspas que costumam vir junto ao colar no painel de segredos. Um
        # caractere desses no cabeçalho faz o requests abortar toda requisição.
        key = "".join((key or "").split()).strip('"').strip("'")
        self._headers = {"apikey": key}
        if not key.startswith(("sb_secret_", "sb_publishable_")):
            self._headers["Authorization"] = f"Bearer {key}"
        self._shared = session
        if session is not None:
            session.headers.update(self._headers)
        self._local = threading.local()

    @property
    def http(self):
        if self._shared is not None:
            return self._shared
        sess = getattr(self._local, "session", None)
        if sess is None:
            import requests

            sess = requests.Session()
            sess.headers.update(self._headers)
            self._local.session = sess
        return sess

    def _obj_url(self, key: str) -> str:
        return f"{self.base}/object/{self.bucket}/{quote(_check_key(key))}"

    @staticmethod
    def _effective_status(resp) -> int:
        """O Supabase Storage às vezes devolve HTTP 400 com o código real no corpo."""
        code = resp.status_code
        if code == 400:
            try:
                body = resp.json()
                inner = int(str(body.get("statusCode", "")).strip() or 0)
                if inner:
                    return inner
            except Exception:
                pass
        return code

    def _request(self, method: str, url: str, **kw):
        import requests

        last_exc: Exception | None = None
        for attempt in range(1, self.retries + 1):
            try:
                resp = self.http.request(method, url, timeout=self.timeout, **kw)
            except (requests.exceptions.ConnectionError, requests.exceptions.Timeout) as exc:
                last_exc = exc
                log.warning("Supabase Storage sem resposta (tentativa %s/%s): %s", attempt, self.retries, _short(exc))
                # Uma conexão reaproveitada pode ter sido fechada pelo servidor:
                # descarta a sessão desta thread antes de tentar outra vez.
                if self._shared is None:
                    self._local.session = None
            except Exception as exc:  # URL malformada, cabeçalho inválido etc.: não adianta repetir
                log.error("Requisição ao Supabase Storage inválida: %s", _short(exc))
                raise StorageFailure(_MSG_INDISPONIVEL.format(code="ARM-CFG")) from exc
            else:
                if resp.status_code in _RETRY_STATUS and attempt < self.retries:
                    log.warning("Supabase Storage HTTP %s (tentativa %s/%s)", resp.status_code, attempt, self.retries)
                else:
                    return resp
            time.sleep(self.backoff * attempt)
        raise StorageFailure(_MSG_INDISPONIVEL.format(code="ARM-REDE")) from last_exc

    def _fail(self, resp, action: str) -> StorageFailure:
        status = self._effective_status(resp)
        log.warning("Supabase Storage: %s falhou com HTTP %s (%s): %s",
                    action, resp.status_code, status, " ".join(resp.text.split())[:300])
        code = f"ARM-{status}"
        if status in (401, 403):
            return StorageFailure(_MSG_CREDENCIAL.format(code=code))
        if status == 413:
            return StorageFailure(_MSG_GRANDE.format(code=code))
        if status == 415:
            return StorageFailure(_MSG_TIPO.format(code=code))
        if status == 404 and action == "gravar":
            return StorageFailure(_MSG_BUCKET.format(code=code))
        return StorageFailure(_MSG_INDISPONIVEL.format(code=code))

    def put(self, key, data, content_type="application/pdf"):
        resp = self._request(
            "POST",
            self._obj_url(key),
            data=data,
            headers={"Content-Type": content_type, "x-upsert": "true", "cache-control": "3600"},
        )
        if resp.status_code not in (200, 201):
            raise self._fail(resp, "gravar")

    def get(self, key):
        resp = self._request("GET", self._obj_url(key))
        if resp.status_code == 200:
            return resp.content
        if self._effective_status(resp) in (400, 404):
            raise StorageFailure("O arquivo solicitado não foi encontrado no armazenamento.")
        raise self._fail(resp, "ler")

    def delete(self, key):
        resp = self._request("DELETE", self._obj_url(key))
        if resp.status_code not in (200, 204, 400, 404):
            log.warning("Remoção Supabase falhou: HTTP %s", resp.status_code)

    def exists(self, key):
        resp = self._request("GET", self._obj_url(key), headers={"Range": "bytes=0-0"})
        if resp.status_code in (200, 206):
            return True
        if self._effective_status(resp) in (400, 404):
            return False
        raise self._fail(resp, "consultar")

    def ensure_bucket(self) -> bool:
        """Cria o bucket privado se ele não existir. Retorna True se criou."""
        resp = self._request("GET", f"{self.base}/bucket/{self.bucket}")
        if resp.status_code == 200:
            return False
        resp = self._request(
            "POST",
            f"{self.base}/bucket",
            json={"id": self.bucket, "name": self.bucket, "public": False,
                  "allowed_mime_types": ["application/pdf", "image/png", "image/jpeg"]},
        )
        if resp.status_code not in (200, 201):
            raise StorageFailure(f"Não foi possível criar o bucket '{self.bucket}' (HTTP {resp.status_code}).")
        return True

    def healthcheck(self):
        resp = self._request("GET", f"{self.base}/bucket/{self.bucket}")
        if resp.status_code != 200:
            status = self._effective_status(resp)
            hint = {
                401: "a chave foi recusada — gere uma Secret key (sb_secret_…) e atualize [storage] supabase_key",
                403: "a chave foi recusada — gere uma Secret key (sb_secret_…) e atualize [storage] supabase_key",
                404: "o bucket não existe — confira [storage] bucket ou crie-o no painel do Supabase",
            }.get(status, "verifique a URL, a chave e o nome do bucket")
            raise StorageFailure(f"Bucket '{self.bucket}' inacessível (HTTP {resp.status_code}): {hint}.")


def build_store(settings, engine: sa.Engine, *, http_session_factory: Callable | None = None) -> FileStore:
    backend = settings.storage_backend
    if backend == "supabase":
        session = http_session_factory() if http_session_factory else None
        return SupabaseFileStore(settings.supabase_url, settings.supabase_key, settings.storage_bucket, session=session)
    if backend == "database":
        return DatabaseFileStore(engine)
    return LocalFileStore(settings.local_storage_dir)
