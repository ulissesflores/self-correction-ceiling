<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/banner-pt-BR-dark.svg">
  <img alt="Na ablação pública de um bot de texto para SQL, a parcela que compila é 19 pontos maior com o corretor de consultas; a com nota 4+ difere em 0." src="assets/brand/banner-pt-BR-light.svg" width="100%">
</picture>

[English](README.md) · **Português (Brasil)** · [Español](README.es.md) · [Italiano](README.it.md) · [עברית](README.he.md)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24041990.svg)](https://doi.org/10.5281/zenodo.24041990)
[![Código: Apache-2.0](https://img.shields.io/badge/code-Apache--2.0-blue.svg)](LICENSE)
[![Conteúdo: CC BY 4.0](https://img.shields.io/badge/content-CC%20BY%204.0-lightgrey.svg)](LICENSES/CC-BY-4.0.txt)
[![Python](https://img.shields.io/badge/python-%E2%89%A53.11-blue.svg)](.github/workflows/ci.yml)
[![Testes](https://img.shields.io/badge/tests-selected_numbers_asserted-brightgreen.svg)](tests/test_paper_numbers.py)
[![Proveniência](https://img.shields.io/badge/reproducible-SHA--256_chain-success.svg)](REPRODUCIBILITY.md)
[![OpenSSF Best Practices](https://www.bestpractices.dev/projects/18559/badge)](https://www.bestpractices.dev/projects/18559)

`0.1.1` · DOI de conceito [10.5281/zenodo.24041990](https://doi.org/10.5281/zenodo.24041990) · [github.com/ulissesflores/self-correction-ceiling](https://github.com/ulissesflores/self-correction-ceiling)

</div>

> [!IMPORTANT]
> **Achado.** Na ablação pública do LinkedIn SQL Bot (Chen et al., 2025, Tabela 2; uma execução, um juiz LLM, sem
> intervalos de confiança), a parcela de consultas que compilam é **19 pontos** maior com o corretor de consultas, e a parcela com
> nota 4+ difere em **0**. O erro silencioso (consulta que compila sem nota 4+) não é observado. Os inteiros
> impressos o situam em **48-53%** das perguntas com o corretor. Eles não dizem o que o corretor causou nem distinguem o
> modelo do teto de outras explicações.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/cards-pt-BR-dark.svg">
  <img alt="+19 pontos na parcela que compila: 95% com o corretor, 76% sem ele; 0 pontos na parcela com nota 4+: 47% com o corretor, 47% sem ele; 48-53% erro silencioso com o corretor: limite, não medida (29-53% sem ele); 0,27 correlação de compilar com a parcela 4+; do recall de tabelas com ela: 0,91." src="assets/brand/cards-pt-BR-light.svg" width="100%">
</picture>

Este repositório é o pacote companheiro de um estudo do teto de acurácia de pipelines agênticos de
texto para SQL. Traz o modelo de forma fechada com demonstrações, um Monte Carlo que serve de teste de
resposta conhecida dele, a aritmética da ablação pública, quatro figuras bilíngues e uma cadeia de
proveniência SHA-256. Os cenários do modelo são **ilustrativos**: não foram ajustados ao caso.

**Artigo.** O estudo de caso escrito com este pacote (só em português, APA 7; *O teto da autocorreção: o que o
validador não vê no SQL Bot multiagente do LinkedIn*), submetido em 2026-11-07 à disciplina MIT 509 de Engenharia de IA
da American Global Tech University, está em [`docs/paper/`](docs/paper/) exatamente como foi
submetido: [PDF](docs/paper/flores-2026-teto-da-autocorrecao.pdf) (SHA-256 `554e403d93edbb3f…`) e o
[DOCX](docs/paper/flores-2026-teto-da-autocorrecao.docx) de origem; hashes completos em [`docs/paper/SHA256SUMS`](docs/paper/SHA256SUMS). Os números dele
são os da execução selada `runs/v0.1.0`. Ainda não há edição em outro idioma.

## O que isto contribui

1. **Um teto absorvente para um pipeline com validador predominantemente determinístico.** Se a consulta que o
   validador não sinaliza é aceita em definitivo e há um caminho de retorno à recuperação (`r > 0`),
   então, sem silenciamento nem corrupção, `A <= 1 - U`, `U = R(1-G)(1-d_g) + (1-R)(1-G0)(1-d_r)`
   (Proposição 1). O limite só exige a regra de aceitação; para `A` *se aproximar* de `1 - U` é preciso também
   probabilidade positiva de reparo em toda classe não vazia de erros sinalizados. Corolários: sem silenciamento e
   sem corrupção, o corretor `(c, k)` define a velocidade, não o teto; sem retorno à recuperação o teto
   cai para `R[G + (1-G)d_g] + (1-R)G0`; com silenciamento `e > 0` o limite é `c/(c+e)` dos erros de
   geração sinalizados e `rc/(rc+e)` dos erros de recuperação sinalizados, então a acurácia fica
   abaixo do teto sempre que há erro sinalizado ao alcance do corretor; com falsos
   positivos (`f b > 0`) mais ciclos podem reduzir a acurácia; uma identidade de heterogeneidade
   `E[A] - A(E[R], E[G]) = Cov(R, G)(S - d_g F)`. Ver [`docs/THEORY.md`](docs/THEORY.md).
2. **Um teste de resposta conhecida.** Uma simulação em nível de evento, que nunca chama a forma fechada, concorda
   com ela dentro do erro amostral em 8 execuções (abs(z) máximo = 2,186; os quatro cenários compartilham duas
   sementes, então não são oito experimentos independentes). Confere a álgebra, não um sistema de produção.
3. **Um confronto com números públicos.** A aritmética da Tabela 2 de Chen et al. (2025) lida
   pelo modelo, com as hipóteses e os limites declarados
   ([`data/linkedin_ablation.json`](data/linkedin_ablation.json)).

**Trabalhos anteriores.** O modelo de acurácia pós-reparo e a ideia de um teto definido pela cobertura já
existem: Yang et al. (2025, EMNLP, [doi:10.18653/v1/2025.emnlp-main.685](https://doi.org/10.18653/v1/2025.emnlp-main.685)),
Reitich (2026, [arXiv:2604.18245](https://arxiv.org/abs/2604.18245)), Maamari et al. (2024, workshop Table
Representation Learning do NeurIPS,
[arXiv:2408.07702](https://arxiv.org/abs/2408.07702)) e, para cobertura em confiabilidade, Arnold
(1973, [doi:10.1109/T-C.1973.223703](https://doi.org/10.1109/T-C.1973.223703)). A contribuição é instanciar e
compô-los para texto para SQL multiagente com validador predominantemente determinístico (o caso extrai nomes de tabela com um LLM), separando `R`, `G`, `d`,
`c`, `r`, `e` e `f`/`b`, e confrontar o resultado com números públicos.

## Em resumo

| Item | Valor |
|---|---|
| Modelo | `retrieve -> generate -> validate -> correct`; parâmetros `R, G, G0, d_g, d_r, c, k, r, e, f, b` |
| Forma fechada | quatro parcelas aditivas, cadeia de Markov absorvente por erro ([`code/ceiling.py`](code/ceiling.py)) |
| Teste de resposta conhecida | 4 conjuntos de parâmetros x 2 sementes x 200.000 perguntas, abs(z) máx. = 2,186 |
| Evidência pública | Tabela 2 de arXiv:2507.14372 (13 configurações), Seções 3.3.4 e 4 |
| Números publicados | agregados em [`output/results.json`](output/results.json); uma seleção é verificada por asserções em [`tests/test_paper_numbers.py`](tests/test_paper_numbers.py) |
| Selo | `environment -> code -> data -> scores -> figures`, árvores de Merkle RFC 6962 ligadas em uma só raiz |

## Veja funcionando

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/demo/verify-dark.gif">
  <img alt="Terminal: a verificação do selo imprime a raiz e a cabeça da cadeia verificadas, e a replicação termina com run_all: GREEN." src="assets/demo/verify-light.gif" width="100%">
</picture>

## Início rápido

```bash
python3 -m venv .venv && . .venv/bin/activate
python -m pip install -r requirements.txt
python make_provenance.py --verify   # integridade do selo versionado
python run_all.py                    # replicação: regenera, compara, testa, verifica
```

Fim esperado de `python run_all.py` (pontos do pytest e linhas "wrote" omitidos):

```text
[OK] results (0 s)
[OK] figures (pt) (1 s)
[OK] figures (en) (1 s)
[SAME] results.json
[SAME] figures/fig_anatomy_pt.png
  ... (os outros quinze arquivos de figura: SAME, ou WARN a qualquer byte diferente)
[OK] tests (1 s)
[OK] chain verified: root <64 hex> · chain_head <64 hex>
[OK] provenance verify (0 s)
run_all: GREEN
```

## Resultados

O erro silencioso `S` (compila, sem nota 4+) é limitado pelos totais publicados `C` (compila) e
`Q` (nota 4+): `max(0, C - Q) <= S <= min(C, 100 - Q)`. Com `C >= Q` (toda linha abaixo) o limite inferior só é igual a `S` se toda
consulta com nota 4+ compilar; as faixas são calculadas sobre os inteiros impressos. Admitindo o
arredondamento de cada total, a faixa de B.3 é 47-53,5. `S` não é `U`. Se
toda consulta não sinalizada compilar, então `100 U <= C` (`C` é percentual, `U` uma fração) e a parte de `U` sem nota 4+
está dentro de `S`; a parte que o juiz avalia com 4+ não é medida, então os totais não dão limite superior mais apertado
para `U`.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/chart-pt-BR-dark.svg">
  <img alt="Parcela das consultas (%) sem e com o corretor: B.2 compila 76, nota 4+ 47; B.3 compila 95, nota 4+ 47." src="assets/brand/chart-pt-BR-light.svg" width="100%">
</picture>

| Etapa (Chen et al., 2025, Tabela 2) | Compila `C` | Nota 4+ `Q` | Faixa identificada de `S` |
|---|---|---|---|
| B.2, sem o corretor de consultas | 76 | 47 | 29-53 |
| B.3, com o corretor de consultas | 95 | 47 | 48-53 |
| A.1, só esquemas | 88 | 9 | 79-88 |
| A.4, com agrupamentos, atributos e exemplos | 96 | 49 | 47-51 |

A variação de `S` de B.2 para B.3 fica entre -5 e +24 pontos nos inteiros impressos, e entre -6,5 e +25,5 com o
arredondamento: os totais são compatíveis com a conversão de erros visíveis em silenciosos, com nenhuma mudança e com uma
queda. `0` pontos é a diferença entre dois inteiros publicados, não prova de
efeito ausente. Cruzar compilação e nota em cada configuração identificaria a variação de `S`; acompanhar cada pergunta
nas duas identificaria as transições individuais. O artigo original não publica nem uma coisa nem outra. Nas 13
configurações, a correlação de compilar com a parcela com nota 4+ é 0,27, e a do recall de tabelas, 0,91; as configurações
compartilham componentes, então isso é descritivo.

![Ablação publicada com a faixa identificada do erro silencioso](output/figures/fig_ablation_pt.png)

Cenário ilustrativo do modelo (`R = 0,78`, `G = 0,60`, `G0 = 0`, `d_g = 0,45`, `d_r = 0,60`,
`r = 0,30`; `R` é escolhido perto do recall de tabelas da configuração completa só para orientação, uma
grandeza diferente de recuperar todas as tabelas necessárias):

| Grandeza | Valor |
|---|---|
| Sem correção | 0,4680 |
| Teto `1 - U` (com retorno à recuperação) | 0,7404 |
| Teto do pipeline linear (`r = 0`) | 0,6084 |
| Corretor semântico (`c = 0,50`, `e = 0,05`), `k = 2` | 0,6054 |
| Corretor só de compilação (`c = 0,03`, `e = 0,90`), `k = 2` | 0,4738 |
| Corretor só de compilação com falsos positivos (`f = 0,10`, `b = 0,50`): melhor `k` de 0 a 20 | 0 |

A última linha vale só para esse corretor: com os mesmos falsos positivos, um corretor semântico ganha com cada ciclo
(0,4680 em `k = 0`, 0,5346 em `k = 1`, 0,6689 em `k = 20`). Em geral o melhor número de ciclos pode ser finito ou pode não existir
([`docs/THEORY.md`](docs/THEORY.md), Corolário 3).

![Modelo: acurácia por ciclos de correção](output/figures/fig_ceiling_pt.png)

As outras duas figuras são a intuição do teto (`fig_anatomy`: o que o validador enxerga) e
o fluxo de escrita de consultas do caso com os controles propostos (`fig_architecture`). Todas as figuras existem
em inglês e português (`output/figures/*_en.*`, `*_pt.*`), em PNG e SVG; a afirmação por trás de cada
uma está na docstring de [`scripts/make_figures.py`](scripts/make_figures.py).

## O que é e o que não é afirmado

| Afirmado | Não afirmado | Congelado |
|---|---|---|
| A Proposição 1 e seus corolários valem no modelo declarado | Que algum sistema de produção seja descrito pelo modelo, ou que seu validador nunca reexamine uma consulta aceita | `output/results.json` e `output/figures/`, selados |
| A aritmética da Tabela 2 é a impressa; as faixas identificadas decorrem dela sem hipóteses adicionais | Que os dados provem o mecanismo ou o distingam de outras explicações, ou que o corretor seja a causa (uma execução, um juiz, sem intervalos) | `data/linkedin_ablation.json` (valores copiados da página, com o hash do PDF) |
| O modelo separa `R`, `G`, `d`, `c`, `r`, `e`, `f`/`b` | Que os parâmetros dos cenários estimem o caso, ou que a ideia de um teto de cobertura seja nova | O selo de `runs/` |

## Integridade

Uma única cadeia SHA-256 sela ambiente, código, dados, pontuações e figuras; um byte alterado muda
a raiz. Recalcule a partir do disco a qualquer momento:

```bash
python make_provenance.py --verify
```

O comando imprime a raiz da execução atual, `v0.1.2`, que é o campo `root` de `runs/v0.1.2/manifest.json`. O artigo usa os
números de `v0.1.0`, cujo registro continua em `runs/`. As figuras de `output/figures/` estão no selo; o README, as
imagens de `assets/` e as notas de teoria não, e testes conferem números selecionados neles.

A verificação mostra que os arquivos correspondem à raiz registrada; não dá uma prova externa de data, e uma reescrita
consistente de arquivos, manifesto e cadeia também passaria, então a raiz precisa ser ancorada fora do repositório. O arquivo do
Zenodo faz isso para `v0.1.0`; `v0.1.2` ainda não está em nenhuma versão publicada. O mecanismo, o que prova e o que não prova estão em
[`REPRODUCIBILITY.md`](REPRODUCIBILITY.md); a decisão que manteve o README fora do selo é
[`docs/adr/0004-readme-and-brand-assets-outside-the-seal.md`](docs/adr/0004-readme-and-brand-assets-outside-the-seal.md).

## Estrutura

```text
code/                 modelo (ceiling.py), simulação (simulate.py), resultados (analysis.py),
                      ferramentas de proveniência incorporadas (provenance_chain.py, freeze_env.py)
scripts/              make_figures.py (mapa de afirmações na docstring)
data/                 linkedin_ablation.json (Tabela 2 e Seções 3.3.4 e 4, com localizador)
docs/                 THEORY.md (enunciados, demonstrações, escopo); paper/ (o artigo submetido, PDF e
                      DOCX, com SHA256SUMS); adr/ (decisões)
output/               results.json, figures/ (pt e en, PNG e SVG)
assets/brand/         imagens do README em cinco idiomas, desenhadas a partir dos dados, e seus testes
assets/demo/          gravações de terminal (roteiros vhs e GIFs)
runs/                 manifesto selado, sha256sums.txt, CHAIN.jsonl
configs/stages.json   as etapas da cadeia
tests/                valores numéricos verificados por asserções, teste de resposta conhecida, disjunção das etapas, números dos README, mais
                      verificações de propriedade parametrizadas da proposição numa grade de parâmetros
run_all.py            ponto de entrada único; make_provenance.py constrói e verifica o selo
```

## Autoria

**Carlos Ulisses Flores**, Codex Hash Research Laboratory

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/lab-lockup-dark.png">
  <img alt="Codex Hash Research Laboratory" src="assets/brand/lab-lockup-light.png" width="300">
</picture>

[![ORCID](https://img.shields.io/badge/ORCID-0000--0002--6034--7765-a6ce39.svg)](https://orcid.org/0000-0002-6034-7765)
[![Website](https://img.shields.io/badge/web-ulissesflores.com-informational.svg)](https://ulissesflores.com) ·
[Página deste repositório](https://ulissesflores.com/repositorios/self-correction-ceiling)
[![Lattes](https://img.shields.io/badge/Lattes-6905246706890561-blue.svg)](http://lattes.cnpq.br/6905246706890561)

## Citação

Cite o DOI de conceito, [10.5281/zenodo.24041990](https://doi.org/10.5281/zenodo.24041990), que cobre todas as versões e resolve para a
mais recente:

```bibtex
@software{flores_self_correction_ceiling,
  author  = {Flores, Carlos Ulisses},
  title   = {The self-correction ceiling: what a deterministic validator cannot see in
             multi-agent text-to-SQL},
  year    = {2026},
  version = {0.1.1},
  doi     = {10.5281/zenodo.24041990},
  url     = {https://doi.org/10.5281/zenodo.24041990}
}
```

O DOI de conceito é o que se cita para o projeto; cada versão também tem o seu DOI de versão,
listado no registro do Zenodo (o arquivo da `0.1.0-rc1` é [10.5281/zenodo.24041991](https://doi.org/10.5281/zenodo.24041991)). Metadados legíveis por máquina:
[`CITATION.cff`](CITATION.cff), [`codemeta.json`](codemeta.json), [`.zenodo.json`](.zenodo.json).

## Licença

Dupla: código sob [Apache-2.0](LICENSE) (`LICENSES/Apache-2.0.txt`); texto, figuras e dados do
autor sob [CC BY 4.0](LICENSES/CC-BY-4.0.txt). Material de terceiros conserva os seus termos: os números transcritos de
Chen et al. (2025) e o emblema da universidade na capa do artigo. A marca do laboratório não é coberta por nenhuma das
duas licenças. Ver [`NOTICE`](NOTICE).

## Referências âncora

- Chen, A., et al. (2025). Text-to-SQL for enterprise data analytics.
  [arXiv:2507.14372](https://doi.org/10.48550/arXiv.2507.14372).
- Yang, Z., Zhang, Y., Wang, Y., Xu, Z., Lin, J., & Sui, Z. (2025). A probabilistic inference scaling
  theory for LLM self-correction. *Proceedings of EMNLP 2025*, 13573-13587.
  [doi:10.18653/v1/2025.emnlp-main.685](https://doi.org/10.18653/v1/2025.emnlp-main.685).
- Reitich, F. (2026). Correction and corruption: a two-rate view of error flow in LLM protocols.
  [arXiv:2604.18245](https://arxiv.org/abs/2604.18245).
- Maamari, K., Abubaker, F., Jaroslawicz, D., & Mhedhbi, A. (2024). The death of schema linking?
  Text-to-SQL in the age of well-reasoned language models. Table Representation Learning workshop,
  NeurIPS 2024. [arXiv:2408.07702](https://arxiv.org/abs/2408.07702).
- Arnold, T. F. (1973). The concept of coverage and its effect on the reliability model of a
  repairable system. *IEEE Transactions on Computers*, C-22.
  [doi:10.1109/T-C.1973.223703](https://doi.org/10.1109/T-C.1973.223703).

## Nota de correção

**2026-12-22.** As versões 0.1.0 e 0.1.1 diziam que ao menos 94,74% das consultas que passaram a compilar não passaram a ter nota 4+; com o arredondamento, são 94,44%, se nenhuma nota 4+ se perdeu e nenhuma consulta deixou de compilar. Três casos numéricos extremos também foram corrigidos na execução `v0.1.2`; nenhum outro número publicado muda. Veja [`ERRATA.md`](ERRATA.md).
