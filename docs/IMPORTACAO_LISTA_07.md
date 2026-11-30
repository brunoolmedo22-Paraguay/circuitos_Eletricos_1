# Relatório — Importação da Lista 07 (Boylestad, 12ª ed., caps. 11 e 13 a 19)

Insumos do docente: `PROMPT_MESTRE.md`, `manifesto_lista07.csv`, `Lista_07_original.txt` e os capítulos 11 e
13 a 19 do Boylestad, *Introdução à análise de circuitos*, 12ª ed., Pearson, 2012 (única fonte consultada).
Pacote versionado em `conteudo/pacotes/boylestad_12ed_lista_07/`.

## 1. Resultado

| Item | Antes | Depois |
|---|---:|---:|
| Lista 03 (3.01–3.27) | 27 | 27 (inalterados) |
| Lista 04 (4.01–4.22) | 22 | 22 (inalterados) |
| Adicional (A.01–A.15) | 15 | 15 (inalterados) |
| **Lista 07 (7.01–7.104, exceto 7.18)** | 0 | **103** |
| Total de Exercícios Propostos (instalação nova) | 64 | 167 |
| Vínculos exercício–figura | 64 | 64 (a Lista 07 não publica figuras do livro) |

Contagens obtidas numa instalação nova com a importação automática ligada (SQLite e PostgreSQL 16). No banco de
produção, os números dependem do que já existe lá (veja § 7).

### Por capítulo

| Capítulo | Título | Declarado na lista | Ocorrências | Cadastrados | Pendentes |
|---:|---|---:|---:|---:|---:|
| 11 | Indutores | — | 3 | 3 | 0 |
| 13 | Formas de ondas alternadas senoidais | 12 | 12 | 12 | 0 |
| 14 | Os dispositivos básicos e os fasores | 26 | 26 | 25 | 1 (7.18) |
| 15 | Circuitos de correntes alternadas em série e em paralelo | 25 | 21 | 21 | 0 |
| 16 | Circuitos de corrente alternada em série-paralelo | 14 | 14 | 14 | 0 |
| 17 | Métodos de análise e tópicos selecionados (corrente alternada) | 8 | 8 | 8 | 0 |
| 18 | Teoremas sobre circuitos (corrente alternada) | 11 | 11 | 11 | 0 |
| 19 | Potência (CA) | 9 | 9 | 9 | 0 |
| **Total** | | **108** | **104** | **103** | **1** |

## 2. Discrepância 108 × 104 × 103

* **108** é o total declarado em `Lista_07_original.txt`: soma dos subtotais dos capítulos 13 a 19 (105) mais os
  3 problemas do capítulo 11 (que não tem subtotal).
* **104** é o número de ocorrências explícitas: o capítulo 15 declara 25, mas enumera 21 (diferença de 4).
* **103** é o número de pares capítulo/problema distintos: o problema 1 do capítulo 14 aparece duas vezes
  (Seção 14.2 e “Seção 14.3”).

Nenhum problema foi acrescentado para completar o total declarado, e nenhum foi renumerado. A lista original e o
manifesto foram copiados para o pacote sem alterações (conferido por SHA-256 nos testes).

## 3. Pendências (itens não publicados)

| Código | Ocorrência | Motivo | Situação |
|---|---|---|---|
| **7.18** | Cap. 14, “Seção 14.3”, problema 1 | No livro (p. 527) a Seção 14.3 começa no problema 4; o problema 1 pertence à Seção 14.2 e já está cadastrado como 7.16. | Código reservado; **não cadastrado** até esclarecimento do docente. Nenhum substituto escolhido. |
| Figuras (72 fichas, 71 figuras) | Todas as figuras do livro citadas na Lista 07 | Não há autorização registrada para publicar recortes do livro, e o repositório no GitHub é **público**. | As fichas trazem a referência exata (número da figura e página impressa); o aluno consulta o exemplar. Ver § 5 para publicar recortes autorizados. |

## 4. Observações registradas (itens publicados)

Nenhuma bloqueia a publicação; todas estão nas fichas, sem alterar dados do livro.

* **7.09** (cap. 13, probl. 24): o livro imprime “α = 30” sem unidade do ângulo — a descrição pede que o aluno
  explicite a interpretação adotada.
* **7.11** (cap. 13, probl. 31): o livro pede a diferença de fase em milissegundos, mas não informa a frequência —
  a descrição pede que o aluno explicite a hipótese adotada.
* **7.21** (cap. 14, probl. 35): no livro, os problemas 28 a 36 ficam sob o título da Seção 14.5 (coerente com o
  manifesto).
* **7.37** (cap. 14, probl. 54): os itens seguem o livro, que passa de c) para e) (não há item d).
* **7.49** e **7.58**: “repita o problema anterior, exceto o item (c)” — os itens mantêm a identificação original.
* **7.47, 7.49, 7.56, 7.58** dependem dos problemas 7, 9, 27 e 29 (exercícios 7.46, 7.48, 7.55 e 7.57); **7.100**
  depende do Problema 12 do capítulo 19, que não está na lista. Em todos, os itens foram reproduzidos na ficha e a
  dependência está nos Materiais de apoio.
* **7.87** e **7.90** usam a mesma figura (18.119), como indica a legenda do livro (“Problemas 15 e 31”).
* As observações finais da lista original dizem que ela “abrange os capítulos 13 ao 19”, mas a seleção inclui
  também a Seção 11.12 (3 problemas). Os 3 foram mantidos, conforme a seleção e o manifesto.

## 5. Como funciona

**Mesmo mecanismo das Listas 03 e 04.** As fichas (`Lista_07_Carga_Plataforma.txt`) têm exatamente os campos do
formulário “Novo exercício” e são importadas automaticamente na inicialização por `resolucoes/importacao.py`, uma
única vez por versão (marcador no banco). Não há módulo, tabela ou tela nova.

* **Código:** 7.01 a 7.104, na ordem do manifesto, com a lacuna em 7.18. Ordenação numérica (7.09 < 7.10 <
  7.99 < 7.100) e filtro “Lista 07” obtidos do próprio código, como nas listas anteriores.
* **Título:** descritivo, terminando em “(Boylestad, cap. N, problema P)”.
* **Unidade ou tema:** a seção conferida no livro (ex.: “Seção 15.3 — Configuração em série”).
* **Enunciado:** redigido para o cadastro, com todos os itens, dados, unidades, sinais e ângulos do livro.
* **Descrição complementar:** instruções de apresentação (referências do circuito, equações, cálculos
  intermediários, unidades, notação fasorial) e, nos 11 exercícios com gráfico ou esboço, recomendação do Falstad.
* **Materiais de apoio:** referência com capítulo, seção, problema, página impressa e figura/página.
* **Disponível para entregas:** Sim (103).

**Conferência automática antes de gravar** (se algo falhar, nada é gravado):
manifesto ↔ fichas (código, capítulo, seção e problema), código reservado sem ficha, pares capítulo/problema únicos,
103 fichas e quantidade por capítulo, figura citada no enunciado igual à do índice `REFERENCIAS_FIGURAS.txt` para
aquele capítulo/problema (nunca deduzida do número do problema), página da figura nos materiais, problemas sem
figura sem citação de figura.

**Publicar um recorte autorizado depois:** colocar `Figuras/FIG_<cap>_<num>.png` no pacote e acrescentar à ficha a
linha “Arquivo de apoio da figura: FIG_<cap>_<num>.png (recorte autorizado)”. A importação confere o nome contra o
índice e vincula a figura ao exercício existente (mesmo título, ainda sem figura), sem recriá-lo.

## 6. Correção incluída: painel “Pacotes de exercícios”

Defeito anterior a esta entrega: as especificações das Listas 03/04 e do Adicional compartilham a mesma pasta, e o
painel *Configurações → Pacotes de exercícios* usava a pasta como chave dos componentes. O Streamlit recusava as
chaves duplicadas (`StreamlitDuplicateElementKey`) e a página parava ali (o diagnóstico abaixo também não aparecia).
Agora cada painel usa o marcador do pacote. Teste de interface dedicado: falha sem a correção e passa com ela.

## 7. Publicação em produção

A importação acontece quando a aplicação reinicia com o código novo (`[app] import_packs`, ligado por padrão).
Depois do merge na `main`, o Streamlit Community Cloud reimplanta a aplicação; se não reimplantar sozinho, use
*Manage app → Reboot app*. Para conferir: *Exercícios Resolvidos → Administração → Configurações → Pacotes de
exercícios* deve mostrar “Boylestad, 12ª ed., caps. 11 e 13 a 19 — Lista 07 · 103 fichas · 103 criado(s)”.

Se algum código 7.xx já existir no banco de produção (criado à mão), ele é preservado e aparece como “mantido sem
alteração”. **A publicação em produção não foi verificada daqui** (sem acesso ao Supabase deste ambiente).

## 8. Testes executados

| Bateria | Resultado |
|---|---|
| `pytest`, SQLite (armazenamento no banco e em disco) | **145 aprovados**, 2 ignorados (RLS, só PostgreSQL) |
| `pytest`, PostgreSQL 16 real + SQLite | **229 aprovados**, 2 ignorados (RLS nos cenários SQLite) |
| Navegador real (`tests/e2e_navegador.py`, Chromium, instalação nova, desktop e celular) | **73/73 verificações** |

Específicos da Lista 07 (`tests/test_importacao_lista07.py`): arquivos do docente intactos; discrepância
108/104/103 recalculada a partir da lista original; manifesto na mesma ordem da lista; 7.18 reservado e o
problema 1 do cap. 14 cadastrado uma única vez; 103 fichas íntegras e iguais às do manifesto; 13 figuras/páginas
conferidas no livro; coerência de todas as referências com o índice; nenhuma figura publicada; dependências e
subitens; Falstad nos itens com gráfico; ausência de respostas; validador bloqueando 6 tipos de inconsistência;
importação dos 103 campos idênticos às fichas; ordenação e filtro; listas anteriores, figuras, entregas, edições e
marcadores **idênticos** antes e depois; idempotência (repetição e reinício); nova versão do pacote não sobrescreve
nem reativa exercícios editados ou desativados; excluído não volta sozinho e só administrador reimporta; entrega
completa e aprovação num exercício da Lista 07; página Exercícios Propostos renderizada (filtro Lista 07 com 103
cartões na ordem correta, busca “15.124” → 7.44, nenhuma imagem); painel de pacotes sem erro.

No navegador (antes e depois de reiniciar o servidor): 103 exercícios da Lista 07 visíveis ao aluno, sem o 7.18;
busca “15.124” encontra só o 7.44; enunciado e referência exibidos; nenhuma figura do livro. Captura:
`docs/capturas/22_lista07_exercicio.png`.

## 9. Arquivos

| Arquivo | Alteração |
|---|---|
| `conteudo/pacotes/boylestad_12ed_lista_07/` | **Novo** — fichas, índice de referências de figuras, inventário de conferência, lista original e manifesto (sem alterações). |
| `resolucoes/importacao.py` | Pacote da Lista 07; cabeçalho com capítulo; conferência contra manifesto e índice por capítulo; figura opcional; legenda com o capítulo da ficha. |
| `resolucoes/ui/views_admin.py` | Correção das chaves duplicadas no painel de pacotes (§ 6). |
| `tests/test_importacao_lista07.py` | **Novo** — 23 testes (47 casos no SQLite com as parametrizações). |
| `tests/test_importacao.py`, `tests/test_importacao_adicional.py` | Totais do catálogo combinado (167 exercícios, 64 figuras). |
| `tests/e2e_navegador.py` | Verificações da Lista 07. |
| `.github/workflows/validar-exercicios.yml` | Inclui os testes da Lista 07. |
| `docs/`, `README.md` | Este relatório, registro de alterações, relatório de testes e captura. |

**Não alterados:** exercícios e figuras das Listas 03, 04 e Adicional, regras de entrega (YouTube + PDF + Falstad),
avaliação, autenticação, permissões, banco de dados (nenhuma tabela ou coluna nova) e demais módulos.

## 10. Exercícios cadastrados

Legenda: * = problema com asterisco no livro; Pág. = página impressa do enunciado; Figura (pág.) = figura do livro e
página em que aparece. Estado: “Conferido” = número, seção, página, figura, dependências e subitens conferidos no
livro, ficha íntegra e disponível para entregas.

| Código | Cap. | Seção | Probl. | Pág. | Figura (pág.) | Título | Estado |
|---|---:|---|---:|---:|---|---|---|
| 7.01 | 11 | 11.12 | 43 | 427 | 11.108 (427) | Correntes de estado estacionário em circuito com dois indutores | Conferido |
| 7.02 | 11 | 11.12 | 44 | 427 | 11.109 (427) | Correntes e tensões de estado estacionário com indutor e capacitores | Conferido |
| 7.03 | 11 | 11.12 | 46 | 427 | 11.111 (427) | Correntes e tensões de estado estacionário em circuito com indutores e capacitores | Conferido |
| 7.04 | 13 | 13.2 | 2 | 487 | 13.82 (487) | Características de um sinal senoidal de corrente | Conferido |
| 7.05 | 13 | 13.2 | 3 | 487 | 13.83 (487) | Características de uma onda quadrada periódica | Conferido |
| 7.06 | 13 | 13.4 | 11 | 487 | sem figura | Conversão de ângulos de radianos para graus | Conferido |
| 7.07 | 13 | 13.4 | 14 | 488 | sem figura | Frequência e período a partir da velocidade angular | Conferido |
| 7.08 | 13 | 13.5 | 18 | 488 | sem figura | Esboço da função 6 sen 754t com diferentes unidades na abscissa | Conferido |
| 7.09 | 13 | 13.5 | 24\* | 488 | sem figura | Expressão de uma tensão senoidal a partir de um ponto conhecido | Conferido |
| 7.10 | 13 | 13.6 | 27 | 488 | 13.85 (488) | Expressões analíticas de formas de onda com ângulo de fase em graus | Conferido |
| 7.11 | 13 | 13.6 | 31 | 488 | sem figura | Diferença de fase entre tensão e corrente senoidais | Conferido |
| 7.12 | 13 | 13.7 | 39 | 489 | 13.92 (489) | Valor médio de uma forma de onda periódica retangular | Conferido |
| 7.13 | 13 | 13.7 | 43 | 489 | 13.96 (490) | Valor médio por inspeção e por cálculo | Conferido |
| 7.14 | 13 | 13.8 | 47 | 491 | sem figura | Valores rms de expressões senoidais | Conferido |
| 7.15 | 13 | 13.8 | 52\* | 491 | 13.103 (491) | Período, frequência, valor médio e valor rms em telas de osciloscópio | Conferido |
| 7.16 | 14 | 14.2 | 1 | 527 | sem figura | Função senoidal e sua derivada no mesmo gráfico | Conferido |
| 7.17 | 14 | 14.2 | 3 | 527 | sem figura | Derivadas de expressões senoidais | Conferido |
| 7.18 | 14 | 14.3 | 1 | — | — | — | **Pendente — não cadastrado** |
| 7.19 | 14 | 14.3 | 20\* | 528 | sem figura | Identificação do elemento R, L ou C a partir de v e i | Conferido |
| 7.20 | 14 | 14.5 | 28\* | 528 | sem figura | Potência média e fator de potência a partir de v e i | Conferido |
| 7.21 | 14 | 14.5 | 35\* | 529 | 14.82 (529) | Correntes senoidais em dois capacitores em paralelo | Conferido |
| 7.22 | 14 | 14.9 | 38\* | 529 | sem figura | Conversão de números complexos para a forma polar | Conferido |
| 7.23 | 14 | 14.9 | 39 | 529 | sem figura | Conversão de números complexos para a forma retangular | Conferido |
| 7.24 | 14 | 14.10 | 41 | 529 | sem figura | Adição de números complexos na forma retangular | Conferido |
| 7.25 | 14 | 14.10 | 42 | 529 | sem figura | Subtração de números complexos na forma retangular | Conferido |
| 7.26 | 14 | 14.10 | 43 | 530 | sem figura | Operações com números complexos na forma polar | Conferido |
| 7.27 | 14 | 14.10 | 44 | 530 | sem figura | Multiplicação de números complexos na forma retangular | Conferido |
| 7.28 | 14 | 14.10 | 45 | 530 | sem figura | Multiplicação de números complexos na forma polar | Conferido |
| 7.29 | 14 | 14.10 | 46 | 530 | sem figura | Divisão de números complexos na forma polar | Conferido |
| 7.30 | 14 | 14.10 | 47 | 530 | sem figura | Divisão de números complexos com resultado na forma retangular | Conferido |
| 7.31 | 14 | 14.10 | 48\* | 530 | sem figura | Expressões com números complexos e resultado na forma retangular | Conferido |
| 7.32 | 14 | 14.10 | 49\* | 530 | sem figura | Expressões com números complexos e resultado na forma polar | Conferido |
| 7.33 | 14 | 14.10 | 50\* | 530 | sem figura | Equações com números complexos: determinação de x e y | Conferido |
| 7.34 | 14 | 14.10 | 51\* | 530 | sem figura | Equações com números complexos: determinação de x, y e θ | Conferido |
| 7.35 | 14 | 14.12 | 52 | 530 | sem figura | Expressões senoidais na forma fasorial | Conferido |
| 7.36 | 14 | 14.12 | 53\* | 530 | sem figura | Expressões em seno e em cosseno na forma fasorial | Conferido |
| 7.37 | 14 | 14.12 | 54 | 530 | sem figura | Fasores convertidos em expressões senoidais de 60 Hz | Conferido |
| 7.38 | 14 | 14.12 | 55 | 530 | 14.84 (530) | Tensão desconhecida em sistema série com fasores | Conferido |
| 7.39 | 14 | 14.12 | 56 | 530 | 14.85 (530) | Corrente desconhecida em sistema paralelo com fasores | Conferido |
| 7.40 | 14 | 14.12 | 57 | 530 | 14.86 (531) | Tensão desconhecida em sistema com três tensões conhecidas | Conferido |
| 7.41 | 14 | 14.12 | 58\* | 530 | 14.87 (531) | Corrente desconhecida em sistema paralelo com i₃ = 2i₂ | Conferido |
| 7.42 | 15 | 15.2 | 1 | 582 | 15.120 (583) | Impedância de componentes nas formas polar e retangular | Conferido |
| 7.43 | 15 | 15.2 | 2 | 582 | 15.121 (583) | Corrente em elementos R, L e C com álgebra complexa | Conferido |
| 7.44 | 15 | 15.3 | 5 | 582 | 15.124 (583) | Impedância total de circuitos em série e diagrama de impedâncias | Conferido |
| 7.45 | 15 | 15.3 | 6 | 582 | 15.125 (584) | Circuito em série mais simples para tensão e corrente dadas | Conferido |
| 7.46 | 15 | 15.3 | 7 | 584 | 15.126 (584) | Análise completa de um circuito RL em série | Conferido |
| 7.47 | 15 | 15.3 | 8 | 584 | 15.127 (584) | Análise completa de um circuito RC em série — depende do probl. 7 (7.46) | Conferido |
| 7.48 | 15 | 15.3 | 9 | 584 | 15.128 (584) | Análise completa de um circuito RLC em série | Conferido |
| 7.49 | 15 | 15.3 | 10 | 584 | 15.129 (584) | Análise de um circuito RLC em série com L e C especificados — depende do probl. 9 (7.48) | Conferido |
| 7.50 | 15 | 15.4 | 14 | 585 | 15.133 (585) | Regra dos divisores de tensão em circuitos CA em série | Conferido |
| 7.51 | 15 | 15.4 | 16\* | 585 | 15.135 (586) | Circuito RLC em série: fasores, potência e divisor de tensão | Conferido |
| 7.52 | 15 | 15.4 | 18\* | 585 | 15.136 (586) | Componentes em série na caixa para potência e fator de potência dados | Conferido |
| 7.53 | 15 | 15.7 | 24 | 587 | 15.142 (588) | Admitância total de circuitos em paralelo | Conferido |
| 7.54 | 15 | 15.7 | 25 | 587 | 15.143 (588) | Admitância total de circuitos série-paralelo | Conferido |
| 7.55 | 15 | 15.8 | 27 | 587 | 15.144 (588) | Análise completa de um circuito RL em paralelo | Conferido |
| 7.56 | 15 | 15.8 | 28 | 587 | 15.145 (588) | Análise completa de um circuito RC em paralelo — depende do probl. 27 (7.55) | Conferido |
| 7.57 | 15 | 15.8 | 29 | 587 | 15.146 (589) | Análise completa de um circuito RLC em paralelo | Conferido |
| 7.58 | 15 | 15.8 | 30 | 587 | 15.147 (589) | Análise de um circuito RLC em paralelo com L e C especificados — depende do probl. 29 (7.57) | Conferido |
| 7.59 | 15 | 15.9 | 31 | 587 | 15.148 (589) | Regra dos divisores de corrente em circuitos CA | Conferido |
| 7.60 | 15 | 15.12 | 39\* | 587 | 15.154 (590) | Circuito em paralelo: análise fasorial e circuito em série equivalente | Conferido |
| 7.61 | 15 | 15.12 | 40 | 587 | 15.155 (590) | Componentes em paralelo na caixa para potência e fator de potência dados | Conferido |
| 7.62 | 15 | 15.13 | 43 | 590 | 15.158 (591) | Medidas de fase em telas de osciloscópio de duplo traço | Conferido |
| 7.63 | 16 | 16.2 | 1 | 612 | 16.38 (612) | Circuito série-paralelo: impedância total, correntes e tensão no indutor | Conferido |
| 7.64 | 16 | 16.2 | 2 | 612 | 16.39 (612) | Circuito série-paralelo com as regras dos divisores | Conferido |
| 7.65 | 16 | 16.2 | 3 | 612 | 16.40 (612) | Impedância total, divisores e potência média em circuito série-paralelo | Conferido |
| 7.66 | 16 | 16.2 | 4 | 612 | 16.41 (612) | Circuito série-paralelo alimentado por fonte de corrente | Conferido |
| 7.67 | 16 | 16.2 | 5 | 612 | 16.42 (612) | Corrente da fonte, tensão no capacitor e potência média | Conferido |
| 7.68 | 16 | 16.2 | 6\* | 613 | 16.43 (613) | Corrente I₁, divisor de tensão e tensão Vab | Conferido |
| 7.69 | 16 | 16.2 | 7\* | 613 | 16.44 (613) | Corrente I₁, tensão V₁ e potência média em circuito série-paralelo | Conferido |
| 7.70 | 16 | 16.2 | 8 | 613 | 16.45 (613) | Impedância e admitância totais e verificação da LKC | Conferido |
| 7.71 | 16 | 16.2 | 9\* | 613 | 16.46 (613) | Circuito série-paralelo com fonte senoidal: correntes, tensões e potência | Conferido |
| 7.72 | 16 | 16.2 | 10\* | 613 | 16.47 (614) | Circuito série-paralelo com fonte de corrente: tensões e corrente fasoriais | Conferido |
| 7.73 | 16 | 16.2 | 11 | 613 | 16.48 (614) | Impedância total, divisor de tensão e lei de Ohm em circuito série-paralelo | Conferido |
| 7.74 | 16 | 16.3 | 12 | 614 | 16.49 (614) | Corrente em circuito em cascata com elemento reativo | Conferido |
| 7.75 | 16 | 16.3 | 13 | 614 | 16.50 (614) | Potência média em resistor de circuito em cascata | Conferido |
| 7.76 | 16 | 16.3 | 14 | 614 | 16.51 (615) | Corrente em circuito em cascata alimentado por fonte de corrente | Conferido |
| 7.77 | 17 | 17.3 | 2 | 641 | 17.58 (641) | Conversão de fonte de tensão CA em fonte de corrente | Conferido |
| 7.78 | 17 | 17.3 | 3 | 641 | 17.59 (641) | Conversão de fonte de corrente CA em fonte de tensão | Conferido |
| 7.79 | 17 | 17.4 | 10\* | 641 | 17.66 (642) | Análise de malhas em rede com duas fontes de tensão | Conferido |
| 7.80 | 17 | 17.4 | 11 | 641 | 17.67 (642) | Análise de malhas em circuito com várias malhas e duas fontes | Conferido |
| 7.81 | 17 | 17.5 | 17\* | 642 | 17.73 (643) | Tensões nodais em circuito com duas fontes de corrente | Conferido |
| 7.82 | 17 | 17.5 | 20 | 642 | 17.76 (643) | Tensões nodais em circuito com fonte de tensão e fonte de corrente | Conferido |
| 7.83 | 17 | 17.7 | 37 | 645 | 17.90 (645) | Conversão Δ-Y ou Y-Δ e corrente da fonte | Conferido |
| 7.84 | 17 | 17.7 | 39 | 645 | 17.92 (645) | Conversão Δ-Y ou Y-Δ em rede com resistores, capacitores e indutor | Conferido |
| 7.85 | 18 | 18.2 | 3\* | 677 | 18.107 (677) | Superposição com fonte de tensão e fonte de corrente CA | Conferido |
| 7.86 | 18 | 18.2 | 4\* | 677 | 18.108 (677) | Superposição com fontes CA e CC: expressão senoidal da corrente | Conferido |
| 7.87 | 18 | 18.3 | 15\* | 679 | 18.119 (679) | Equivalente de Thévenin entre os pontos a e b | Conferido |
| 7.88 | 18 | 18.3 | 16\* | 679 | 18.120 (679) | Equivalente de Thévenin em circuito em ponte | Conferido |
| 7.89 | 18 | 18.3 | 17\* | 679 | 18.121 (679) | Equivalente de Thévenin com fonte de tensão e fonte de corrente | Conferido |
| 7.90 | 18 | 18.4 | 31 | 680 | 18.119 (679) | Equivalente de Norton entre os pontos a e b | Conferido |
| 7.91 | 18 | 18.4 | 33\* | 680 | 18.126 (680) | Equivalente de Norton em circuito com fonte de tensão e fonte de corrente | Conferido |
| 7.92 | 18 | 18.4 | 34\* | 680 | 18.127 (680) | Equivalente de Norton em circuito com duas fontes de tensão | Conferido |
| 7.93 | 18 | 18.5 | 45 | 680 | 18.130 (681) | Impedância de carga para máxima transferência de potência | Conferido |
| 7.94 | 18 | 18.5 | 47\* | 681 | 18.132 (681) | Máxima transferência de potência em circuito com duas fontes | Conferido |
| 7.95 | 18 | 18.5 | 52 | 681 | 18.134 (681) | Resistência de carga para máxima potência com reatância fixa na carga | Conferido |
| 7.96 | 19 | 19.1 a 19.8 | 3 | 707 | 19.46 (707) | Potências totais, triângulo de potências e corrente da fonte | Conferido |
| 7.97 | 19 | 19.1 a 19.8 | 4 | 707 | 19.47 (707) | PT, QT e ST de cargas em paralelo | Conferido |
| 7.98 | 19 | 19.1 a 19.8 | 10 | 709 | sem figura | Impedância e potência média de um sistema com fator de potência adiantado | Conferido |
| 7.99 | 19 | 19.1 a 19.8 | 11 | 709 | sem figura | Impedância e potência média de um sistema com fator de potência atrasado | Conferido |
| 7.100 | 19 | 19.1 a 19.8 | 13\* | 709 | 19.54 (709) | Potências totais e identificação dos componentes das cargas — depende do probl. 12 (fora da lista) | Conferido |
| 7.101 | 19 | 19.9 | 16\* | 710 | sem figura | Correção do fator de potência de uma pequena fábrica | Conferido |
| 7.102 | 19 | 19.9 | 17 | 710 | sem figura | Correção do fator de potência da carga de um gerador | Conferido |
| 7.103 | 19 | 19.9 | 18 | 710 | sem figura | Triângulo de potências e correção do fator de potência de uma fábrica | Conferido |
| 7.104 | 19 | 19.10 | 20 | 710 | 19.58 (710) | Leituras de voltímetro, amperímetro e wattímetro e impedância da carga | Conferido |
