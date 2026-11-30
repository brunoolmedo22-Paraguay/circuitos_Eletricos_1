# Relatório — Lista 07 (Boylestad, 12ª ed., caps. 11 e 13 a 19)

Insumos do docente: `PROMPT_MESTRE.md`, `manifesto_lista07.csv`, `Lista_07_original.txt`, os capítulos 11 e 13 a 19
do Boylestad, *Introdução à análise de circuitos*, 12ª ed., Pearson, 2012 (única fonte consultada) e, na segunda
etapa, o pacote de auditoria independente com três SVGs piloto (`Lista07_Piloto_SVG_e_Auditoria.zip`).
Pacote versionado em `conteudo/pacotes/boylestad_12ed_lista_07/`.

## 1. Resultado

| Item | Antes | Depois |
|---|---:|---:|
| Lista 03 (3.01–3.27) | 27 | 27 (inalterados) |
| Lista 04 (4.01–4.22) | 22 | 22 (inalterados) |
| Adicional (A.01–A.15) | 15 | 15 (inalterados) |
| **Lista 07 (7.01–7.104, exceto 7.18)** | 0 | **103** |
| Total de Exercícios Propostos (instalação nova) | 64 | **167** |
| Vínculos exercício–figura (instalação nova) | 64 | **136** (64 anteriores + 72 da Lista 07) |
| Figuras próprias da Lista 07 (SVG) | — | **71** arquivos (a 18.119 serve a 7.87 e 7.90) |
| Exercícios da Lista 07 sem figura no livro | — | 31 (continuam sem figura) |

Contagens obtidas em instalações novas com a importação automática ligada (SQLite e PostgreSQL 16). No banco de
produção, os números dependem do que já existe lá (veja § 7).

### Por capítulo

| Capítulo | Título | Declarado na lista | Ocorrências | Cadastrados | Com figura | Pendentes |
|---:|---|---:|---:|---:|---:|---:|
| 11 | Indutores | — | 3 | 3 | 3 | 0 |
| 13 | Formas de ondas alternadas senoidais | 12 | 12 | 12 | 6 | 0 |
| 14 | Os dispositivos básicos e os fasores | 26 | 26 | 25 | 5 | 1 (7.18) |
| 15 | Circuitos de correntes alternadas em série e em paralelo | 25 | 21 | 21 | 21 | 0 |
| 16 | Circuitos de corrente alternada em série-paralelo | 14 | 14 | 14 | 14 | 0 |
| 17 | Métodos de análise e tópicos selecionados (corrente alternada) | 8 | 8 | 8 | 8 | 0 |
| 18 | Teoremas sobre circuitos (corrente alternada) | 11 | 11 | 11 | 11 | 0 |
| 19 | Potência (CA) | 9 | 9 | 9 | 4 | 0 |
| **Total** | | **108** | **104** | **103** | **72** | **1** |

## 2. Discrepância 108 × 104 × 103

* **108** é o total declarado em `Lista_07_original.txt`: soma dos subtotais dos capítulos 13 a 19 (105) mais os
  3 problemas do capítulo 11 (que não tem subtotal).
* **104** é o número de ocorrências explícitas: o capítulo 15 declara 25, mas enumera 21 (diferença de 4).
* **103** é o número de pares capítulo/problema distintos: o problema 1 do capítulo 14 aparece duas vezes
  (Seção 14.2 e “Seção 14.3”).

Nenhum problema foi acrescentado para completar o total declarado, e nenhum foi renumerado. A lista original e o
manifesto foram copiados para o pacote sem alterações (conferido por SHA-256 nos testes).

## 3. Pendências

| Item | Situação |
|---|---|
| **7.18** (cap. 14, “Seção 14.3”, problema 1) | No livro (p. 527) a Seção 14.3 começa no problema 4; o problema 1 pertence à Seção 14.2 e já é o 7.16. Código **reservado e não cadastrado** até esclarecimento do docente. Nenhum substituto escolhido. |
| **Figura 16.47 / exercício 7.72** | No livro, o elemento rotulado **R₂ = 1,2 kΩ** está desenhado com o **símbolo de indutor**. O esquema reproduz o original e a legenda da figura traz uma nota sobre isso. O docente deve confirmar se o elemento é resistor ou indutor (muda o cálculo de Z_T). |
| **Produção** | A importação ocorre quando a aplicação reinicia com o código novo. A publicação no Supabase **não foi verificada daqui** (procedimento no § 7). |

## 4. Observações registradas (não bloqueiam a publicação)

* **7.09** (cap. 13, probl. 24): o livro imprime “α = 30” sem unidade; a descrição pede que o aluno explicite a
  interpretação adotada.
* **7.11** (cap. 13, probl. 31): pede a diferença de fase em milissegundos sem informar a frequência; a descrição
  pede que o aluno explicite a hipótese adotada.
* **7.13 / Figura 13.96:** o livro imprime “5” na origem do eixo e “2025” juntos na terceira transição (sobreposição
  tipográfica de 20 e 25); os intervalos são iguais na escala e foram reproduzidos como 5, 10, 15, 20 e 25 ms.
* **7.43 / Figura 15.121(b):** o livro rotula o indutor como X_L com o valor 2 mH (indutância); reproduzido como no
  original.
* **7.55, 7.56, 7.60 / Figuras 15.144, 15.145, 15.154:** o livro desenha fonte de tensão (E ou e, com +/−) e
  informa a corrente da fonte (Iₛ ou iₛ); reproduzido como no original.
* **7.79 / Figura 17.66:** o rótulo R₁ fica entre o resistor de 5 Ω e o indutor central; atribuído ao resistor,
  único resistor adjacente (o enunciado pede a corrente “no resistor R₁”), na mesma posição relativa do livro.
* **7.37** (cap. 14, probl. 54): os itens seguem o livro, que passa de c) para e).
* **7.49** e **7.58**: “repita o problema anterior, exceto o item (c)” — itens com a identificação original.
* **7.47, 7.49, 7.56, 7.58** dependem dos problemas 7, 9, 27 e 29 (exercícios 7.46, 7.48, 7.55 e 7.57); **7.100**
  depende do Problema 12 do cap. 19, fora da lista. Os itens foram reproduzidos nas fichas.
* As observações finais da lista original dizem que ela “abrange os capítulos 13 ao 19”, mas a seleção inclui a
  Seção 11.12 (3 problemas), mantidos conforme a seleção e o manifesto.

## 5. Diagramas próprios (SVG)

**Sem recortes do livro.** Como não há autorização registrada para publicar recortes e o repositório é público,
cada figura foi **redesenhada por programa** a partir dos dados técnicos do problema: nenhuma imagem raster,
recorte ou contorno vetorial copiado do PDF. As referências bibliográficas (figura e página) continuam nas fichas.

**Biblioteca reutilizável.** `scripts/diagramas/esquemas.py` reúne os componentes (resistor em zigue-zague, indutor
com ou sem núcleo, capacitor, fontes CA/CC/de corrente/controladas, terra, terminais, nós, setas de corrente,
polaridades, setas Z_T/Y_T, caixas, instrumentos, gráficos e telas de osciloscópio) com a identidade visual dos SVGs
já publicados na plataforma: fundo branco, traço #24313c de 2,3 px, Arial 16 px, correntes e tensões em azul.
Os módulos `scripts/diagramas/lista07_cap*.py` descrevem cada figura e `scripts/diagramas/gerar_lista07.py` grava
`Figuras/FIG_<capítulo>_<número>.svg`. Um teste garante que os arquivos publicados são exatamente a saída do gerador.

**Piloto da auditoria.** Os três SVGs piloto do capítulo 11 (11.108, 11.109, 11.111) foram conferidos com o livro e
estão corretos em topologia, valores, sentidos, polaridades e terra (faltava só o rótulo “E” das fontes). Foram
redesenhados na biblioteca comum para manter a identidade visual (o piloto usava resistor retangular).

**Formas de onda e osciloscópios.** Os gráficos do capítulo 13 reproduzem eixos, marcas, níveis, instantes e cotas.
As telas de osciloscópio (13.103 e 15.158) usam grade de 10 × 8 divisões com amplitudes, níveis médios, períodos e
fases **medidos nas coordenadas vetoriais do PDF** (ajuste senoidal, erro inferior a 0,035 divisão).

**Auditoria individual.** As 71 figuras foram conferidas uma a uma, lado a lado (figura do livro × render do SVG no
Chromium): topologia e conectividade, valores e unidades, fontes, polaridades, sentidos de corrente, nós, terminais,
terra e, nos gráficos, escalas, divisões, amplitudes e fases. Resultado e descrição técnica de cada figura:
`conteudo/pacotes/boylestad_12ed_lista_07/INVENTARIO_LISTA_07.md` (seção “Auditoria individual das figuras”).
Galeria das 71 figuras: `docs/capturas/25_lista07_figuras.png`.

## 6. Importação e persistência

Mesmo mecanismo das Listas 03 e 04 (`resolucoes/importacao.py`), sem tabela, coluna ou tela nova.

* **SVG completo:** `_FIG_FILE` e `_INSTRUCAO` aceitam `.svg` além de `.png`; o nome do arquivo é validado contra a
  figura do índice (`FIG_<cap>_<num>.svg`), nunca derivado do código do exercício; a figura 18.119 é um único
  arquivo com dois vínculos (7.87 e 7.90).
* **Validação estrita:** cada SVG é XML bem formado, começa com `<svg`, tem largura e altura inteiras, título igual à
  figura e nenhuma imagem embutida, script ou referência externa; não pode haver figura ausente, arquivo excedente,
  nem ficha com a frase antiga de figura indisponível. Se algo falhar, nada é gravado.
* **Versão do pacote:** para a Lista 07, o hash considera fichas, índice, manifesto e cada arquivo gráfico — trocar
  só um SVG já é uma versão nova. As Listas 03/04 e o Adicional mantêm o hash antigo (testado), por isso **não são
  reaplicadas** em produção.
* **Instalação existente (sem figuras):** os 103 exercícios **não são recriados**. A importação só complementa:
  vincula a figura ao exercício identificado (mesmo título, mesmo enunciado ou a referência ao problema ainda nos
  materiais), troca **apenas** a frase “A Figura X não é reproduzida nesta plataforma…” pela linha do arquivo do
  esquema, e atualiza dimensões/legenda das figuras do próprio pacote. Identificadores, títulos, enunciados,
  descrições, demais textos, estado de ativação, entregas, avaliações e históricos ficam intactos.
* **Nunca:** recria exercício excluído pela administração (só “Importar ausentes” faz isso — agora já com a figura),
  reativa desativados, sobrescreve figura enviada pelo docente ou duplica vínculos.
* **Correção incluída (etapa anterior):** chaves únicas no painel *Configurações → Pacotes de exercícios*.

## 7. Publicação em produção

Depois do merge na `main`, o Streamlit Community Cloud reimplanta a aplicação (ou use *Manage app → Reboot app*).
Na inicialização, a Lista 07 é reaplicada uma vez (versão nova). Resultado esperado no banco que já tem a Lista 07
sem figuras: **0 exercícios criados** e **até 72 figuras vinculadas** a exercícios existentes (menos as de exercícios
excluídos pela administração ou que já tenham figura do docente). Para conferir: *Administração → Configurações →
Pacotes de exercícios* (“Boylestad, 12ª ed., caps. 11 e 13 a 19 — Lista 07”) e um exercício com figura em
*Exercícios Propostos* (por exemplo, busca “15.124”). **A publicação em produção não foi verificada daqui.**

## 8. Testes executados (esta etapa)

| Bateria | Resultado |
|---|---|
| `pytest`, SQLite (armazenamento no banco e em disco), Python 3.13 | **160 aprovados**, 2 ignorados (RLS, só PostgreSQL) |
| `pytest`, **PostgreSQL 16 real** + SQLite | **248 aprovados**, 2 ignorados (RLS nos cenários SQLite) |
| `pytest`, **Python 3.11** (como no CI): bateria completa / arquivos de importação | **160 aprovados**, 2 ignorados / **85 aprovados** |
| **Navegador real** (`tests/e2e_navegador.py`, Chromium, instalação nova, desktop e celular, com reinício do servidor) | **82/82 verificações** |

`tests/test_importacao_lista07.py` (29 testes, 62 casos no SQLite) cobre:

* **Integridade e correspondência:** discrepância 108/104/103, manifesto, 7.18 reservado, fichas × livro, 13
  figuras e páginas conferidas, nome do SVG derivado da figura validada.
* **Os 71 SVGs:**
  * todos presentes, sem raster ou PDF;
  * idênticos à saída do gerador;
  * o validador bloqueia arquivo ausente, excedente, com imagem embutida, com título errado ou com XML inválido, e
    também nome ou extensão errados na ficha e frase antiga.
* **Versões:** as das listas anteriores ficam inalteradas; a versão da Lista 07 muda quando muda um SVG.
* **Cenário A (instalação nova):**
  * 167 exercícios e 136 vínculos;
  * a figura certa em cada exercício, com a 18.119 compartilhada;
  * os 31 exercícios sem figura continuam sem figura.
* **Cenário B (instalação existente):**
  * reconstrói a 1ª versão publicada, sem figuras (idêntica à versão do commit anterior, exceto o preâmbulo);
  * simula uso real antes da atualização: entregas aprovada e em andamento, título e materiais editados pelo
    docente, figura enviada pelo docente, um exercício desativado e outro excluído;
  * depois da atualização: nenhum exercício criado ou apagado;
  * identificadores, edições, ativação, entregas, avaliações, arquivos e listas anteriores idênticos;
  * 70 figuras vinculadas, frase antiga trocada só onde a figura foi vinculada e figura do docente intacta;
  * a operação é idempotente e persiste após reinício; o exercício excluído só volta por “Importar ausentes”, já
    com a figura.
* **Atualização e interface:**
  * nova versão de figura atualiza sem duplicar;
  * entrega completa num exercício da Lista 07;
  * página Exercícios Propostos renderizada: 136 imagens; 72 no filtro Lista 07, com legendas; busca “15.124” mostra
    a figura certa; 7.06 sem figura;
  * painel de pacotes sem erro.

No navegador (antes e depois de reiniciar o servidor):
* 103 exercícios visíveis ao aluno, sem o 7.18;
* a busca “15.124” leva ao 7.44, com o diagrama SVG carregado abaixo do enunciado e a legenda do esquema próprio;
  “Ampliar figura” funciona;
* a busca “18.119” encontra 7.87 e 7.90;
* o 7.06 continua sem figura;
* no celular (390 px), o diagrama da 16.48 cabe na tela sem corte.

Capturas:
* `docs/capturas/22_lista07_exercicio.png`
* `docs/capturas/23_lista07_ampliada.png`
* `docs/capturas/24_lista07_celular.png`
* `docs/capturas/25_lista07_figuras.png`

## 9. Arquivos

| Arquivo | Alteração |
|---|---|
| `conteudo/pacotes/boylestad_12ed_lista_07/Figuras/` | **Novo** — 71 esquemas próprios em SVG. |
| `conteudo/pacotes/boylestad_12ed_lista_07/Lista_07_Carga_Plataforma.txt` | Nas 72 fichas com figura, a frase “não é reproduzida” deu lugar à linha do arquivo do esquema; nada mais mudou. |
| `conteudo/pacotes/boylestad_12ed_lista_07/INVENTARIO_LISTA_07.md`, `REFERENCIAS_FIGURAS.txt` | Coluna do arquivo SVG, auditoria individual das figuras e pendências atualizadas. |
| `scripts/diagramas/` | **Novo** — biblioteca de componentes, módulos por capítulo e gerador. |
| `resolucoes/importacao.py` | SVG completo, validação dos SVGs, versão com figuras, complemento de exercícios existentes, excluídos não recriados, legenda do esquema próprio. |
| `tests/test_importacao_lista07.py`, `tests/test_importacao.py`, `tests/test_importacao_adicional.py`, `tests/e2e_navegador.py` | Verificações positivas de figuras, cenários A e B, totais 167/136. |
| `docs/` | Este relatório, registro de alterações, relatório de testes e capturas. |

**Não alterados:** exercícios e figuras das Listas 03, 04 e Adicional (e suas versões de pacote), regras de entrega
(YouTube + PDF + Falstad), avaliação, autenticação, permissões, banco de dados e demais módulos. Lista original e
manifesto do docente sem alterações.

## 10. Exercícios cadastrados

Legenda: * = problema com asterisco no livro; Pág. = página impressa do enunciado; Figura (pág.) = figura do livro e
página em que aparece; Arquivo = esquema próprio exibido no exercício. Estado “Conferido” = número, seção, página,
figura, dependências e subitens conferidos no livro; ficha íntegra, disponível para entregas e, quando há figura,
com o diagrama auditado e vinculado.

| Código | Cap. | Seção | Probl. | Pág. | Figura (pág.) | Arquivo | Título | Estado |
|---|---:|---|---:|---:|---|---|---|---|
| 7.01 | 11 | 11.12 | 43 | 427 | 11.108 (427) | `FIG_11_108.svg` | Correntes de estado estacionário em circuito com dois indutores | Conferido |
| 7.02 | 11 | 11.12 | 44 | 427 | 11.109 (427) | `FIG_11_109.svg` | Correntes e tensões de estado estacionário com indutor e capacitores | Conferido |
| 7.03 | 11 | 11.12 | 46 | 427 | 11.111 (427) | `FIG_11_111.svg` | Correntes e tensões de estado estacionário em circuito com indutores e capacitores | Conferido |
| 7.04 | 13 | 13.2 | 2 | 487 | 13.82 (487) | `FIG_13_82.svg` | Características de um sinal senoidal de corrente | Conferido |
| 7.05 | 13 | 13.2 | 3 | 487 | 13.83 (487) | `FIG_13_83.svg` | Características de uma onda quadrada periódica | Conferido |
| 7.06 | 13 | 13.4 | 11 | 487 | sem figura | — | Conversão de ângulos de radianos para graus | Conferido |
| 7.07 | 13 | 13.4 | 14 | 488 | sem figura | — | Frequência e período a partir da velocidade angular | Conferido |
| 7.08 | 13 | 13.5 | 18 | 488 | sem figura | — | Esboço da função 6 sen 754t com diferentes unidades na abscissa | Conferido |
| 7.09 | 13 | 13.5 | 24\* | 488 | sem figura | — | Expressão de uma tensão senoidal a partir de um ponto conhecido | Conferido |
| 7.10 | 13 | 13.6 | 27 | 488 | 13.85 (488) | `FIG_13_85.svg` | Expressões analíticas de formas de onda com ângulo de fase em graus | Conferido |
| 7.11 | 13 | 13.6 | 31 | 488 | sem figura | — | Diferença de fase entre tensão e corrente senoidais | Conferido |
| 7.12 | 13 | 13.7 | 39 | 489 | 13.92 (489) | `FIG_13_92.svg` | Valor médio de uma forma de onda periódica retangular | Conferido |
| 7.13 | 13 | 13.7 | 43 | 489 | 13.96 (490) | `FIG_13_96.svg` | Valor médio por inspeção e por cálculo | Conferido |
| 7.14 | 13 | 13.8 | 47 | 491 | sem figura | — | Valores rms de expressões senoidais | Conferido |
| 7.15 | 13 | 13.8 | 52\* | 491 | 13.103 (491) | `FIG_13_103.svg` | Período, frequência, valor médio e valor rms em telas de osciloscópio | Conferido |
| 7.16 | 14 | 14.2 | 1 | 527 | sem figura | — | Função senoidal e sua derivada no mesmo gráfico | Conferido |
| 7.17 | 14 | 14.2 | 3 | 527 | sem figura | — | Derivadas de expressões senoidais | Conferido |
| 7.18 | 14 | 14.3 | 1 | — | — | — | — | **Pendente — não cadastrado** |
| 7.19 | 14 | 14.3 | 20\* | 528 | sem figura | — | Identificação do elemento R, L ou C a partir de v e i | Conferido |
| 7.20 | 14 | 14.5 | 28\* | 528 | sem figura | — | Potência média e fator de potência a partir de v e i | Conferido |
| 7.21 | 14 | 14.5 | 35\* | 529 | 14.82 (529) | `FIG_14_82.svg` | Correntes senoidais em dois capacitores em paralelo | Conferido |
| 7.22 | 14 | 14.9 | 38\* | 529 | sem figura | — | Conversão de números complexos para a forma polar | Conferido |
| 7.23 | 14 | 14.9 | 39 | 529 | sem figura | — | Conversão de números complexos para a forma retangular | Conferido |
| 7.24 | 14 | 14.10 | 41 | 529 | sem figura | — | Adição de números complexos na forma retangular | Conferido |
| 7.25 | 14 | 14.10 | 42 | 529 | sem figura | — | Subtração de números complexos na forma retangular | Conferido |
| 7.26 | 14 | 14.10 | 43 | 530 | sem figura | — | Operações com números complexos na forma polar | Conferido |
| 7.27 | 14 | 14.10 | 44 | 530 | sem figura | — | Multiplicação de números complexos na forma retangular | Conferido |
| 7.28 | 14 | 14.10 | 45 | 530 | sem figura | — | Multiplicação de números complexos na forma polar | Conferido |
| 7.29 | 14 | 14.10 | 46 | 530 | sem figura | — | Divisão de números complexos na forma polar | Conferido |
| 7.30 | 14 | 14.10 | 47 | 530 | sem figura | — | Divisão de números complexos com resultado na forma retangular | Conferido |
| 7.31 | 14 | 14.10 | 48\* | 530 | sem figura | — | Expressões com números complexos e resultado na forma retangular | Conferido |
| 7.32 | 14 | 14.10 | 49\* | 530 | sem figura | — | Expressões com números complexos e resultado na forma polar | Conferido |
| 7.33 | 14 | 14.10 | 50\* | 530 | sem figura | — | Equações com números complexos: determinação de x e y | Conferido |
| 7.34 | 14 | 14.10 | 51\* | 530 | sem figura | — | Equações com números complexos: determinação de x, y e θ | Conferido |
| 7.35 | 14 | 14.12 | 52 | 530 | sem figura | — | Expressões senoidais na forma fasorial | Conferido |
| 7.36 | 14 | 14.12 | 53\* | 530 | sem figura | — | Expressões em seno e em cosseno na forma fasorial | Conferido |
| 7.37 | 14 | 14.12 | 54 | 530 | sem figura | — | Fasores convertidos em expressões senoidais de 60 Hz | Conferido |
| 7.38 | 14 | 14.12 | 55 | 530 | 14.84 (530) | `FIG_14_84.svg` | Tensão desconhecida em sistema série com fasores | Conferido |
| 7.39 | 14 | 14.12 | 56 | 530 | 14.85 (530) | `FIG_14_85.svg` | Corrente desconhecida em sistema paralelo com fasores | Conferido |
| 7.40 | 14 | 14.12 | 57 | 530 | 14.86 (531) | `FIG_14_86.svg` | Tensão desconhecida em sistema com três tensões conhecidas | Conferido |
| 7.41 | 14 | 14.12 | 58\* | 530 | 14.87 (531) | `FIG_14_87.svg` | Corrente desconhecida em sistema paralelo com i₃ = 2i₂ | Conferido |
| 7.42 | 15 | 15.2 | 1 | 582 | 15.120 (583) | `FIG_15_120.svg` | Impedância de componentes nas formas polar e retangular | Conferido |
| 7.43 | 15 | 15.2 | 2 | 582 | 15.121 (583) | `FIG_15_121.svg` | Corrente em elementos R, L e C com álgebra complexa | Conferido |
| 7.44 | 15 | 15.3 | 5 | 582 | 15.124 (583) | `FIG_15_124.svg` | Impedância total de circuitos em série e diagrama de impedâncias | Conferido |
| 7.45 | 15 | 15.3 | 6 | 582 | 15.125 (584) | `FIG_15_125.svg` | Circuito em série mais simples para tensão e corrente dadas | Conferido |
| 7.46 | 15 | 15.3 | 7 | 584 | 15.126 (584) | `FIG_15_126.svg` | Análise completa de um circuito RL em série | Conferido |
| 7.47 | 15 | 15.3 | 8 | 584 | 15.127 (584) | `FIG_15_127.svg` | Análise completa de um circuito RC em série — depende do probl. 7 (7.46) | Conferido |
| 7.48 | 15 | 15.3 | 9 | 584 | 15.128 (584) | `FIG_15_128.svg` | Análise completa de um circuito RLC em série | Conferido |
| 7.49 | 15 | 15.3 | 10 | 584 | 15.129 (584) | `FIG_15_129.svg` | Análise de um circuito RLC em série com L e C especificados — depende do probl. 9 (7.48) | Conferido |
| 7.50 | 15 | 15.4 | 14 | 585 | 15.133 (585) | `FIG_15_133.svg` | Regra dos divisores de tensão em circuitos CA em série | Conferido |
| 7.51 | 15 | 15.4 | 16\* | 585 | 15.135 (586) | `FIG_15_135.svg` | Circuito RLC em série: fasores, potência e divisor de tensão | Conferido |
| 7.52 | 15 | 15.4 | 18\* | 585 | 15.136 (586) | `FIG_15_136.svg` | Componentes em série na caixa para potência e fator de potência dados | Conferido |
| 7.53 | 15 | 15.7 | 24 | 587 | 15.142 (588) | `FIG_15_142.svg` | Admitância total de circuitos em paralelo | Conferido |
| 7.54 | 15 | 15.7 | 25 | 587 | 15.143 (588) | `FIG_15_143.svg` | Admitância total de circuitos série-paralelo | Conferido |
| 7.55 | 15 | 15.8 | 27 | 587 | 15.144 (588) | `FIG_15_144.svg` | Análise completa de um circuito RL em paralelo | Conferido |
| 7.56 | 15 | 15.8 | 28 | 587 | 15.145 (588) | `FIG_15_145.svg` | Análise completa de um circuito RC em paralelo — depende do probl. 27 (7.55) | Conferido |
| 7.57 | 15 | 15.8 | 29 | 587 | 15.146 (589) | `FIG_15_146.svg` | Análise completa de um circuito RLC em paralelo | Conferido |
| 7.58 | 15 | 15.8 | 30 | 587 | 15.147 (589) | `FIG_15_147.svg` | Análise de um circuito RLC em paralelo com L e C especificados — depende do probl. 29 (7.57) | Conferido |
| 7.59 | 15 | 15.9 | 31 | 587 | 15.148 (589) | `FIG_15_148.svg` | Regra dos divisores de corrente em circuitos CA | Conferido |
| 7.60 | 15 | 15.12 | 39\* | 587 | 15.154 (590) | `FIG_15_154.svg` | Circuito em paralelo: análise fasorial e circuito em série equivalente | Conferido |
| 7.61 | 15 | 15.12 | 40 | 587 | 15.155 (590) | `FIG_15_155.svg` | Componentes em paralelo na caixa para potência e fator de potência dados | Conferido |
| 7.62 | 15 | 15.13 | 43 | 590 | 15.158 (591) | `FIG_15_158.svg` | Medidas de fase em telas de osciloscópio de duplo traço | Conferido |
| 7.63 | 16 | 16.2 | 1 | 612 | 16.38 (612) | `FIG_16_38.svg` | Circuito série-paralelo: impedância total, correntes e tensão no indutor | Conferido |
| 7.64 | 16 | 16.2 | 2 | 612 | 16.39 (612) | `FIG_16_39.svg` | Circuito série-paralelo com as regras dos divisores | Conferido |
| 7.65 | 16 | 16.2 | 3 | 612 | 16.40 (612) | `FIG_16_40.svg` | Impedância total, divisores e potência média em circuito série-paralelo | Conferido |
| 7.66 | 16 | 16.2 | 4 | 612 | 16.41 (612) | `FIG_16_41.svg` | Circuito série-paralelo alimentado por fonte de corrente | Conferido |
| 7.67 | 16 | 16.2 | 5 | 612 | 16.42 (612) | `FIG_16_42.svg` | Corrente da fonte, tensão no capacitor e potência média | Conferido |
| 7.68 | 16 | 16.2 | 6\* | 613 | 16.43 (613) | `FIG_16_43.svg` | Corrente I₁, divisor de tensão e tensão Vab | Conferido |
| 7.69 | 16 | 16.2 | 7\* | 613 | 16.44 (613) | `FIG_16_44.svg` | Corrente I₁, tensão V₁ e potência média em circuito série-paralelo | Conferido |
| 7.70 | 16 | 16.2 | 8 | 613 | 16.45 (613) | `FIG_16_45.svg` | Impedância e admitância totais e verificação da LKC | Conferido |
| 7.71 | 16 | 16.2 | 9\* | 613 | 16.46 (613) | `FIG_16_46.svg` | Circuito série-paralelo com fonte senoidal: correntes, tensões e potência | Conferido |
| 7.72 | 16 | 16.2 | 10\* | 613 | 16.47 (614) | `FIG_16_47.svg` | Circuito série-paralelo com fonte de corrente: tensões e corrente fasoriais | Conferido |
| 7.73 | 16 | 16.2 | 11 | 613 | 16.48 (614) | `FIG_16_48.svg` | Impedância total, divisor de tensão e lei de Ohm em circuito série-paralelo | Conferido |
| 7.74 | 16 | 16.3 | 12 | 614 | 16.49 (614) | `FIG_16_49.svg` | Corrente em circuito em cascata com elemento reativo | Conferido |
| 7.75 | 16 | 16.3 | 13 | 614 | 16.50 (614) | `FIG_16_50.svg` | Potência média em resistor de circuito em cascata | Conferido |
| 7.76 | 16 | 16.3 | 14 | 614 | 16.51 (615) | `FIG_16_51.svg` | Corrente em circuito em cascata alimentado por fonte de corrente | Conferido |
| 7.77 | 17 | 17.3 | 2 | 641 | 17.58 (641) | `FIG_17_58.svg` | Conversão de fonte de tensão CA em fonte de corrente | Conferido |
| 7.78 | 17 | 17.3 | 3 | 641 | 17.59 (641) | `FIG_17_59.svg` | Conversão de fonte de corrente CA em fonte de tensão | Conferido |
| 7.79 | 17 | 17.4 | 10\* | 641 | 17.66 (642) | `FIG_17_66.svg` | Análise de malhas em rede com duas fontes de tensão | Conferido |
| 7.80 | 17 | 17.4 | 11 | 641 | 17.67 (642) | `FIG_17_67.svg` | Análise de malhas em circuito com várias malhas e duas fontes | Conferido |
| 7.81 | 17 | 17.5 | 17\* | 642 | 17.73 (643) | `FIG_17_73.svg` | Tensões nodais em circuito com duas fontes de corrente | Conferido |
| 7.82 | 17 | 17.5 | 20 | 642 | 17.76 (643) | `FIG_17_76.svg` | Tensões nodais em circuito com fonte de tensão e fonte de corrente | Conferido |
| 7.83 | 17 | 17.7 | 37 | 645 | 17.90 (645) | `FIG_17_90.svg` | Conversão Δ-Y ou Y-Δ e corrente da fonte | Conferido |
| 7.84 | 17 | 17.7 | 39 | 645 | 17.92 (645) | `FIG_17_92.svg` | Conversão Δ-Y ou Y-Δ em rede com resistores, capacitores e indutor | Conferido |
| 7.85 | 18 | 18.2 | 3\* | 677 | 18.107 (677) | `FIG_18_107.svg` | Superposição com fonte de tensão e fonte de corrente CA | Conferido |
| 7.86 | 18 | 18.2 | 4\* | 677 | 18.108 (677) | `FIG_18_108.svg` | Superposição com fontes CA e CC: expressão senoidal da corrente | Conferido |
| 7.87 | 18 | 18.3 | 15\* | 679 | 18.119 (679) | `FIG_18_119.svg` | Equivalente de Thévenin entre os pontos a e b | Conferido |
| 7.88 | 18 | 18.3 | 16\* | 679 | 18.120 (679) | `FIG_18_120.svg` | Equivalente de Thévenin em circuito em ponte | Conferido |
| 7.89 | 18 | 18.3 | 17\* | 679 | 18.121 (679) | `FIG_18_121.svg` | Equivalente de Thévenin com fonte de tensão e fonte de corrente | Conferido |
| 7.90 | 18 | 18.4 | 31 | 680 | 18.119 (679) | `FIG_18_119.svg` | Equivalente de Norton entre os pontos a e b | Conferido |
| 7.91 | 18 | 18.4 | 33\* | 680 | 18.126 (680) | `FIG_18_126.svg` | Equivalente de Norton em circuito com fonte de tensão e fonte de corrente | Conferido |
| 7.92 | 18 | 18.4 | 34\* | 680 | 18.127 (680) | `FIG_18_127.svg` | Equivalente de Norton em circuito com duas fontes de tensão | Conferido |
| 7.93 | 18 | 18.5 | 45 | 680 | 18.130 (681) | `FIG_18_130.svg` | Impedância de carga para máxima transferência de potência | Conferido |
| 7.94 | 18 | 18.5 | 47\* | 681 | 18.132 (681) | `FIG_18_132.svg` | Máxima transferência de potência em circuito com duas fontes | Conferido |
| 7.95 | 18 | 18.5 | 52 | 681 | 18.134 (681) | `FIG_18_134.svg` | Resistência de carga para máxima potência com reatância fixa na carga | Conferido |
| 7.96 | 19 | 19.1 a 19.8 | 3 | 707 | 19.46 (707) | `FIG_19_46.svg` | Potências totais, triângulo de potências e corrente da fonte | Conferido |
| 7.97 | 19 | 19.1 a 19.8 | 4 | 707 | 19.47 (707) | `FIG_19_47.svg` | PT, QT e ST de cargas em paralelo | Conferido |
| 7.98 | 19 | 19.1 a 19.8 | 10 | 709 | sem figura | — | Impedância e potência média de um sistema com fator de potência adiantado | Conferido |
| 7.99 | 19 | 19.1 a 19.8 | 11 | 709 | sem figura | — | Impedância e potência média de um sistema com fator de potência atrasado | Conferido |
| 7.100 | 19 | 19.1 a 19.8 | 13\* | 709 | 19.54 (709) | `FIG_19_54.svg` | Potências totais e identificação dos componentes das cargas — depende do probl. 12 (fora da lista) | Conferido |
| 7.101 | 19 | 19.9 | 16\* | 710 | sem figura | — | Correção do fator de potência de uma pequena fábrica | Conferido |
| 7.102 | 19 | 19.9 | 17 | 710 | sem figura | — | Correção do fator de potência da carga de um gerador | Conferido |
| 7.103 | 19 | 19.9 | 18 | 710 | sem figura | — | Triângulo de potências e correção do fator de potência de uma fábrica | Conferido |
| 7.104 | 19 | 19.10 | 20 | 710 | 19.58 (710) | `FIG_19_58.svg` | Leituras de voltímetro, amperímetro e wattímetro e impedância da carga | Conferido |
