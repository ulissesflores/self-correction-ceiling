<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/banner-es-dark.svg">
  <img alt="En la ablación pública de un bot de texto a SQL, la parte que compila es 19 puntos mayor con el corrector; la parte con nota 4+ difiere en 0." src="assets/brand/banner-es-light.svg" width="100%">
</picture>

[English](README.md) · [Português (Brasil)](README.pt-BR.md) · **Español** · [Italiano](README.it.md) · [עברית](README.he.md)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24041990.svg)](https://doi.org/10.5281/zenodo.24041990)
[![Código: Apache-2.0](https://img.shields.io/badge/code-Apache--2.0-blue.svg)](LICENSE)
[![Contenido: CC BY 4.0](https://img.shields.io/badge/content-CC%20BY%204.0-lightgrey.svg)](LICENSES/CC-BY-4.0.txt)
[![Python](https://img.shields.io/badge/python-%E2%89%A53.11-blue.svg)](.github/workflows/ci.yml)
[![Pruebas](https://img.shields.io/badge/tests-selected_numbers_asserted-brightgreen.svg)](tests/test_paper_numbers.py)
[![Procedencia](https://img.shields.io/badge/reproducible-SHA--256_chain-success.svg)](REPRODUCIBILITY.md)
[![OpenSSF Best Practices](https://www.bestpractices.dev/projects/18559/badge)](https://www.bestpractices.dev/projects/18559)

`0.1.1` · DOI de concepto [10.5281/zenodo.24041990](https://doi.org/10.5281/zenodo.24041990) · [github.com/ulissesflores/self-correction-ceiling](https://github.com/ulissesflores/self-correction-ceiling)

</div>

> [!IMPORTANT]
> **Hallazgo.** En la ablación pública del LinkedIn SQL Bot (Chen et al., 2025, Tabla 2; una ejecución, un juez LLM, sin
> intervalos de confianza), la parte de consultas que compilan es **19 puntos** mayor con el corrector de consultas, y la parte con
> nota 4+ difiere en **0**. El error silencioso (consulta que compila sin nota 4+) no se observa. Los enteros
> impresos lo sitúan en el **48-53%** de las preguntas con el corrector. No dicen qué causó el corrector ni distinguen
> el modelo del techo de otras explicaciones.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/cards-es-dark.svg">
  <img alt="+19 puntos en la parte que compila: 95% con el corrector, 76% sin él; 0 puntos en la parte con nota 4+: 47% con el corrector, 47% sin él; 48-53% error silencioso con el corrector: cota, no medida (29-53% sin él); 0,27 correlación de compilar con la parte 4+; del recall de tablas con ella: 0,91." src="assets/brand/cards-es-light.svg" width="100%">
</picture>

Este repositorio es el paquete complementario de un estudio del techo de exactitud de los pipelines agénticos de
texto a SQL. Incluye el modelo en forma cerrada con demostraciones, un Monte Carlo que sirve de prueba de
respuesta conocida de él, la aritmética de la ablación pública, cuatro figuras bilingües y una cadena de
procedencia SHA-256. Los escenarios del modelo son **ilustrativos**: no están ajustados al caso.

**Artículo.** El estudio de caso escrito con este paquete (solo en portugués, APA 7; *O teto da autocorreção: o que o
validador não vê no SQL Bot multiagente do LinkedIn*), presentado el 2026-11-07 en la asignatura MIT 509 de Ingeniería de IA
de la American Global Tech University, está en [`docs/paper/`](docs/paper/) tal como se
presentó: [PDF](docs/paper/flores-2026-teto-da-autocorrecao.pdf) (SHA-256 `554e403d93edbb3f…`) y su
[DOCX](docs/paper/flores-2026-teto-da-autocorrecao.docx) de origen; hashes completos en [`docs/paper/SHA256SUMS`](docs/paper/SHA256SUMS). Sus números
son los de la ejecución sellada `runs/v0.1.0`. Todavía no hay edición en otro idioma.

## Qué aporta

1. **Un techo absorbente para un pipeline con validador predominantemente determinista.** Si la consulta que el
   validador no marca se acepta de forma definitiva y existe un camino de retorno a la recuperación (`r > 0`),
   entonces, sin silenciamiento ni corrupción, `A <= 1 - U`, `U = R(1-G)(1-d_g) + (1-R)(1-G0)(1-d_r)`
   (Proposición 1). La cota solo exige la regla de aceptación; para que `A` *se aproxime* a `1 - U` hace falta además una
   probabilidad positiva de reparación en cada clase no vacía de errores marcados. Corolarios: sin silenciamiento y
   sin corrupción, el corrector `(c, k)` fija la velocidad, no el techo; sin retorno a la recuperación el techo
   baja a `R[G + (1-G)d_g] + (1-R)G0`; con silenciamiento `e > 0` el límite es `c/(c+e)` de los errores de
   generación marcados y `rc/(rc+e)` de los errores de recuperación marcados, así que la exactitud queda
   por debajo del techo siempre que haya algún error marcado al alcance del corrector; con falsos
   positivos (`f b > 0`) más rondas pueden reducir la exactitud; una identidad de heterogeneidad
   `E[A] - A(E[R], E[G]) = Cov(R, G)(S - d_g F)`. Véase [`docs/THEORY.md`](docs/THEORY.md).
2. **Una prueba de respuesta conocida.** Una simulación a nivel de evento, que nunca llama a la forma cerrada, coincide
   con ella dentro del error muestral en 8 ejecuciones (abs(z) máximo = 2,186; los cuatro escenarios comparten dos
   semillas, así que no son ocho experimentos independientes). Comprueba el álgebra, no un sistema de producción.
3. **Una confrontación con números públicos.** La aritmética de la Tabla 2 de Chen et al. (2025) leída
   a través del modelo, con las hipótesis y los límites declarados
   ([`data/linkedin_ablation.json`](data/linkedin_ablation.json)).

**Trabajos previos.** El modelo de exactitud tras la reparación y la idea de un techo fijado por la cobertura ya
existen: Yang et al. (2025, EMNLP, [doi:10.18653/v1/2025.emnlp-main.685](https://doi.org/10.18653/v1/2025.emnlp-main.685)),
Reitich (2026, [arXiv:2604.18245](https://arxiv.org/abs/2604.18245)), Maamari et al. (2024, taller Table
Representation Learning de NeurIPS,
[arXiv:2408.07702](https://arxiv.org/abs/2408.07702)) y, para la cobertura en fiabilidad, Arnold
(1973, [doi:10.1109/T-C.1973.223703](https://doi.org/10.1109/T-C.1973.223703)). La contribución es instanciarlos y
componerlos para texto a SQL multiagente con validador predominantemente determinista (el caso extrae nombres de tabla con un LLM), separando `R`, `G`, `d`,
`c`, `r`, `e` y `f`/`b`, y confrontar el resultado con números públicos.

## De un vistazo

| Elemento | Valor |
|---|---|
| Modelo | `retrieve -> generate -> validate -> correct`; parámetros `R, G, G0, d_g, d_r, c, k, r, e, f, b` |
| Forma cerrada | cuatro términos aditivos, cadena de Markov absorbente por error ([`code/ceiling.py`](code/ceiling.py)) |
| Prueba de respuesta conocida | 4 conjuntos de parámetros x 2 semillas x 200.000 preguntas, abs(z) máx. = 2,186 |
| Evidencia pública | Tabla 2 de arXiv:2507.14372 (13 configuraciones), Secciones 3.3.4 y 4 |
| Números publicados | agregados en [`output/results.json`](output/results.json); una selección se comprueba mediante aserciones en [`tests/test_paper_numbers.py`](tests/test_paper_numbers.py) |
| Sello | `environment -> code -> data -> scores -> figures`, árboles de Merkle RFC 6962 enlazados en una sola raíz |

## Véalo funcionar

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/demo/verify-dark.gif">
  <img alt="Terminal: la verificación del sello imprime la raíz y la cabeza de la cadena verificadas, y la replicación termina con run_all: GREEN." src="assets/demo/verify-light.gif" width="100%">
</picture>

## Inicio rápido

```bash
python3 -m venv .venv && . .venv/bin/activate
python -m pip install -r requirements.txt
python make_provenance.py --verify   # integridad del sello versionado
python run_all.py                    # replicación: regenera, compara, prueba, verifica
```

Final esperado de `python run_all.py` (puntos de pytest y líneas "wrote" omitidos):

```text
[OK] results (0 s)
[OK] figures (pt) (1 s)
[OK] figures (en) (1 s)
[SAME] results.json
[SAME] figures/fig_anatomy_pt.png
  ... (los otros quince archivos de figura: SAME, o WARN ante cualquier byte distinto)
[OK] tests (1 s)
[OK] chain verified: root <64 hex> · chain_head <64 hex>
[OK] provenance verify (0 s)
run_all: GREEN
```

## Resultados

El error silencioso `S` (compila, sin nota 4+) queda acotado por los totales publicados `C` (compila) y
`Q` (nota 4+): `max(0, C - Q) <= S <= min(C, 100 - Q)`. Con `C >= Q` (todas las filas de abajo) la cota inferior solo iguala a `S` si toda
consulta con nota 4+ compila; los rangos se calculan sobre los enteros impresos. Admitiendo el
redondeo de cada total, el rango de B.3 es 47-53,5. `S` no es `U`. Si
toda consulta no marcada compila, entonces `100 U <= C` (`C` es un porcentaje, `U` una fracción) y la parte de `U` sin
nota 4+ está dentro de `S`; la parte que el juez califica con 4+ no se mide, así que los totales no dan una cota superior
más ajustada de `U`.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/chart-es-dark.svg">
  <img alt="Parte de las consultas (%) sin y con el corrector: B.2 compila 76, nota 4+ 47; B.3 compila 95, nota 4+ 47." src="assets/brand/chart-es-light.svg" width="100%">
</picture>

| Paso (Chen et al., 2025, Tabla 2) | Compila `C` | Nota 4+ `Q` | Rango identificado de `S` |
|---|---|---|---|
| B.2, sin el corrector de consultas | 76 | 47 | 29-53 |
| B.3, con el corrector de consultas | 95 | 47 | 48-53 |
| A.1, solo esquemas | 88 | 9 | 79-88 |
| A.4, con agrupaciones, atributos y ejemplos | 96 | 49 | 47-51 |

El cambio de `S` de B.2 a B.3 está entre -5 y +24 puntos en los enteros impresos, y entre -6,5 y +25,5 con el
redondeo: los totales son compatibles con una conversión de errores visibles en silenciosos, con la ausencia de cambios y
con una disminución. `0` puntos es la diferencia entre dos enteros publicados, no prueba de un
efecto ausente. Cruzar compilación y nota en cada configuración identificaría el cambio de `S`; seguir cada pregunta en
ambas identificaría las transiciones individuales. El artículo original no publica ninguna de las dos cosas. En las 13
configuraciones, la correlación de compilar con la parte con nota 4+ es 0,27, y la del recall de tablas, 0,91; las
configuraciones comparten componentes, así que esto es descriptivo.

![Ablación publicada con el rango identificado del error silencioso](output/figures/fig_ablation_en.png)

Escenario ilustrativo del modelo (`R = 0,78`, `G = 0,60`, `G0 = 0`, `d_g = 0,45`, `d_r = 0,60`,
`r = 0,30`; `R` se elige cerca del recall de tablas de la configuración completa solo como orientación, una
magnitud distinta de recuperar todas las tablas necesarias):

| Magnitud | Valor |
|---|---|
| Sin corrección | 0,4680 |
| Techo `1 - U` (con retorno a la recuperación) | 0,7404 |
| Techo del pipeline lineal (`r = 0`) | 0,6084 |
| Corrector semántico (`c = 0,50`, `e = 0,05`), `k = 2` | 0,6054 |
| Corrector solo de compilación (`c = 0,03`, `e = 0,90`), `k = 2` | 0,4738 |
| Corrector solo de compilación con falsos positivos (`f = 0,10`, `b = 0,50`): mejor `k` de 0 a 20 | 0 |

La última fila vale solo para ese corrector: con los mismos falsos positivos, un corrector semántico gana con cada ronda
(0,4680 en `k = 0`, 0,5346 en `k = 1`, 0,6689 en `k = 20`). En general el mejor número de rondas puede ser finito o no existir
([`docs/THEORY.md`](docs/THEORY.md), Corolario 3).

![Modelo: exactitud por rondas de corrección](output/figures/fig_ceiling_en.png)

Las figuras selladas existen solo en inglés y portugués (`output/figures/*_en.*`, `*_pt.*`), en PNG y SVG; aquí se muestran las inglesas.
Las otras dos son la intuición del techo (`fig_anatomy`: lo que ve el validador) y el flujo de escritura de consultas del
caso con los controles propuestos (`fig_architecture`); la afirmación detrás de cada una está en la docstring de
[`scripts/make_figures.py`](scripts/make_figures.py).

## Qué se afirma y qué no

| Afirmado | No afirmado | Congelado |
|---|---|---|
| La Proposición 1 y sus corolarios valen en el modelo declarado | Que algún sistema de producción esté descrito por el modelo, o que su validador nunca reexamine una consulta aceptada | `output/results.json` y `output/figures/`, sellados |
| La aritmética de la Tabla 2 es la impresa; los rangos identificados se siguen de ella sin hipótesis adicionales | Que los datos prueben el mecanismo o lo distingan de otras explicaciones, o que el corrector sea la causa (una ejecución, un juez, sin intervalos) | `data/linkedin_ablation.json` (valores copiados de la página, con el hash del PDF) |
| El modelo separa `R`, `G`, `d`, `c`, `r`, `e`, `f`/`b` | Que los parámetros de los escenarios estimen el caso, o que la idea de un techo de cobertura sea nueva | El sello de `runs/` |

## Integridad

Una sola cadena SHA-256 sella entorno, código, datos, puntuaciones y figuras; un byte alterado cambia
la raíz. Recalcúlela desde el disco en cualquier momento:

```bash
python make_provenance.py --verify
```

El comando imprime la raíz de la ejecución actual, `v0.1.2`, que es el campo `root` de `runs/v0.1.2/manifest.json`. El
artículo usa los números de `v0.1.0`, cuyo registro sigue en `runs/`. Las figuras de `output/figures/` están en el sello; el
README, las imágenes de `assets/` y las notas de teoría no, y las pruebas comprueban números seleccionados en ellos.

La verificación muestra que los archivos coinciden con la raíz registrada; no aporta una prueba externa de la fecha, y una
reescritura coherente de archivos, manifiesto y cadena también la superaría, así que la raíz debe anclarse fuera del repositorio.
El archivo de Zenodo lo hace para `v0.1.0`; `v0.1.2` aún no está en ninguna versión publicada. El mecanismo, lo que prueba y lo que no están en
[`REPRODUCIBILITY.md`](REPRODUCIBILITY.md); la decisión que dejó el README fuera del sello es
[`docs/adr/0004-readme-and-brand-assets-outside-the-seal.md`](docs/adr/0004-readme-and-brand-assets-outside-the-seal.md).

## Estructura

```text
code/                 modelo (ceiling.py), simulación (simulate.py), resultados (analysis.py),
                      herramientas de procedencia incorporadas (provenance_chain.py, freeze_env.py)
scripts/              make_figures.py (mapa de afirmaciones en la docstring)
data/                 linkedin_ablation.json (Tabla 2 y Secciones 3.3.4 y 4, con localizador)
docs/                 THEORY.md (enunciados, demostraciones, alcance); paper/ (el artículo presentado, PDF y
                      DOCX, con SHA256SUMS); adr/ (decisiones)
output/               results.json, figures/ (pt y en, PNG y SVG)
assets/brand/         imágenes del README en cinco idiomas, dibujadas a partir de los datos, y sus pruebas
assets/demo/          grabaciones de terminal (guiones vhs y GIF)
runs/                 manifiesto sellado, sha256sums.txt, CHAIN.jsonl
configs/stages.json   las etapas de la cadena
tests/                valores numéricos comprobados mediante aserciones, prueba de respuesta conocida, disyunción de etapas, números de los README, más
                      comprobaciones de propiedad parametrizadas de la proposición sobre una rejilla de parámetros
run_all.py            punto de entrada único; make_provenance.py construye y verifica el sello
```

## Autoría

**Carlos Ulisses Flores**, Codex Hash Research Laboratory

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/lab-lockup-dark.png">
  <img alt="Codex Hash Research Laboratory" src="assets/brand/lab-lockup-light.png" width="300">
</picture>

[![ORCID](https://img.shields.io/badge/ORCID-0000--0002--6034--7765-a6ce39.svg)](https://orcid.org/0000-0002-6034-7765)
[![Website](https://img.shields.io/badge/web-ulissesflores.com-informational.svg)](https://ulissesflores.com) ·
[Página de este repositorio](https://ulissesflores.com/es/repositorios/self-correction-ceiling)
[![Lattes](https://img.shields.io/badge/Lattes-6905246706890561-blue.svg)](http://lattes.cnpq.br/6905246706890561)

## Cita

Cite el DOI de concepto, [10.5281/zenodo.24041990](https://doi.org/10.5281/zenodo.24041990), que cubre todas las versiones y resuelve a la
más reciente:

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

El DOI de concepto es el que se cita para el proyecto; cada versión tiene además su DOI de versión,
listado en el registro de Zenodo (el archivo de la `0.1.0-rc1` es [10.5281/zenodo.24041991](https://doi.org/10.5281/zenodo.24041991)). Metadatos legibles por máquina:
[`CITATION.cff`](CITATION.cff), [`codemeta.json`](codemeta.json), [`.zenodo.json`](.zenodo.json).

## Licencia

Doble: código bajo [Apache-2.0](LICENSE) (`LICENSES/Apache-2.0.txt`); texto, figuras y datos del
autor bajo [CC BY 4.0](LICENSES/CC-BY-4.0.txt). El material de terceros conserva sus propios términos: las cifras
transcritas de Chen et al. (2025) y el emblema de la universidad en la portada del artículo. La marca del laboratorio no
está cubierta por ninguna de las dos licencias. Véase [`NOTICE`](NOTICE).

## Referencias ancla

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

## Nota de corrección

**2026-12-22.** Las versiones 0.1.0 y 0.1.1 decían que al menos el 94,74% de las consultas que pasaron a compilar no pasó a tener nota 4+; con el redondeo, 94,44%, si no se perdió ninguna nota 4+ ni dejó de compilar ninguna consulta. También se corrigieron tres casos numéricos extremos en la ejecución `v0.1.2`; ningún otro número publicado cambia. Véase [`ERRATA.md`](ERRATA.md).
