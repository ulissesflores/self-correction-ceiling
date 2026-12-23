<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/banner-it-dark.svg">
  <img alt="Nell'ablazione pubblica di un bot da testo a SQL, la quota che compila è di 19 punti più alta con il correttore; quella con voto 4+ differisce di 0." src="assets/brand/banner-it-light.svg" width="100%">
</picture>

[English](README.md) · [Português (Brasil)](README.pt-BR.md) · [Español](README.es.md) · **Italiano** · [עברית](README.he.md)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24041990.svg)](https://doi.org/10.5281/zenodo.24041990)
[![Codice: Apache-2.0](https://img.shields.io/badge/code-Apache--2.0-blue.svg)](LICENSE)
[![Contenuto: CC BY 4.0](https://img.shields.io/badge/content-CC%20BY%204.0-lightgrey.svg)](LICENSES/CC-BY-4.0.txt)
[![Python](https://img.shields.io/badge/python-%E2%89%A53.11-blue.svg)](.github/workflows/ci.yml)
[![Test](https://img.shields.io/badge/tests-selected_numbers_asserted-brightgreen.svg)](tests/test_paper_numbers.py)
[![Provenienza](https://img.shields.io/badge/reproducible-SHA--256_chain-success.svg)](REPRODUCIBILITY.md)
[![OpenSSF Best Practices](https://www.bestpractices.dev/projects/18559/badge)](https://www.bestpractices.dev/projects/18559)

`0.1.1` · DOI di concetto [10.5281/zenodo.24041990](https://doi.org/10.5281/zenodo.24041990) · [github.com/ulissesflores/self-correction-ceiling](https://github.com/ulissesflores/self-correction-ceiling)

</div>

> [!IMPORTANT]
> **Risultato.** Nell'ablazione pubblica del LinkedIn SQL Bot (Chen et al., 2025, Tabella 2; un'esecuzione, un giudice
> LLM, senza intervalli di confidenza), la quota di query che compilano è di **19 punti** più alta con il correttore di query, e la quota
> con voto 4+ differisce di **0**. L'errore silenzioso (query che compila senza voto 4+) non è osservato. I numeri
> interi stampati lo collocano al **48-53%** delle domande con il correttore. Non dicono che cosa abbia causato il
> correttore, né distinguono il modello del tetto da altre spiegazioni.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/cards-it-dark.svg">
  <img alt="+19 punti nella quota che compila: 95% con il correttore, 76% senza; 0 punti nella quota con voto 4+: 47% con il correttore, 47% senza; 48-53% errore silenzioso con il correttore: un limite, non una misura (29-53% senza); 0,27 correlazione del compilare con la quota 4+; del recall tabelle con essa: 0,91." src="assets/brand/cards-it-light.svg" width="100%">
</picture>

Questo repository è il pacchetto di accompagnamento di uno studio sul tetto di accuratezza delle pipeline agentiche da
testo a SQL. Contiene il modello in forma chiusa con dimostrazioni, un Monte Carlo che fa da test a risposta
nota del modello, l'aritmetica dell'ablazione pubblica, quattro figure bilingui e una catena di
provenienza SHA-256. Gli scenari del modello sono **illustrativi**: non sono tarati sul caso.

**Articolo.** Lo studio di caso scritto con questo pacchetto (solo in portoghese, APA 7; *O teto da autocorreção: o que o
validador não vê no SQL Bot multiagente do LinkedIn*), presentato il 2026-11-07 per il corso MIT 509 di Ingegneria dell'IA
dell'American Global Tech University, si trova in [`docs/paper/`](docs/paper/) esattamente come è stato
presentato: [PDF](docs/paper/flores-2026-teto-da-autocorrecao.pdf) (SHA-256 `554e403d93edbb3f…`) e il
[DOCX](docs/paper/flores-2026-teto-da-autocorrecao.docx) di origine; hash completi in [`docs/paper/SHA256SUMS`](docs/paper/SHA256SUMS). I suoi numeri
sono quelli dell'esecuzione sigillata `runs/v0.1.0`. Non esiste ancora un'edizione in un'altra lingua.

## Che cosa apporta

1. **Un tetto assorbente per una pipeline con validatore prevalentemente deterministico.** Se la query che il
   validatore non segnala è accettata in via definitiva e c'è un percorso di ritorno al recupero (`r > 0`),
   allora, senza silenziamento né corruzione, `A <= 1 - U`, `U = R(1-G)(1-d_g) + (1-R)(1-G0)(1-d_r)`
   (Proposizione 1). Il limite richiede solo la regola di accettazione; perché `A` *si avvicini* a `1 - U` serve anche una
   probabilità positiva di riparazione per ogni classe non vuota di errori segnalati. Corollari: senza silenziamento e
   senza corruzione, il correttore `(c, k)` fissa la velocità, non il tetto; senza ritorno al recupero il tetto
   scende a `R[G + (1-G)d_g] + (1-R)G0`; con silenziamento `e > 0` il limite è `c/(c+e)` degli errori di
   generazione segnalati e `rc/(rc+e)` degli errori di recupero segnalati, quindi l'accuratezza resta
   sotto il tetto ogni volta che un errore segnalato è alla portata del correttore; con falsi
   positivi (`f b > 0`) più round possono ridurre l'accuratezza; un'identità di eterogeneità
   `E[A] - A(E[R], E[G]) = Cov(R, G)(S - d_g F)`. Vedi [`docs/THEORY.md`](docs/THEORY.md).
2. **Un test a risposta nota.** Una simulazione a livello di evento, che non chiama mai la forma chiusa, concorda
   con essa entro l'errore campionario in 8 esecuzioni (abs(z) massimo = 2,186; i quattro scenari condividono due
   seed, quindi non sono otto esperimenti indipendenti). Verifica l'algebra, non un sistema di produzione.
3. **Un confronto con numeri pubblici.** L'aritmetica della Tabella 2 di Chen et al. (2025) letta
   attraverso il modello, con le ipotesi e i limiti dichiarati
   ([`data/linkedin_ablation.json`](data/linkedin_ablation.json)).

**Lavori precedenti.** Il modello di accuratezza dopo la riparazione e l'idea di un tetto fissato dalla copertura
esistono già: Yang et al. (2025, EMNLP, [doi:10.18653/v1/2025.emnlp-main.685](https://doi.org/10.18653/v1/2025.emnlp-main.685)),
Reitich (2026, [arXiv:2604.18245](https://arxiv.org/abs/2604.18245)), Maamari et al. (2024, workshop Table
Representation Learning di NeurIPS,
[arXiv:2408.07702](https://arxiv.org/abs/2408.07702)) e, per la copertura in affidabilità, Arnold
(1973, [doi:10.1109/T-C.1973.223703](https://doi.org/10.1109/T-C.1973.223703)). Il contributo è istanziarli e
comporli per il testo a SQL multiagente con validatore prevalentemente deterministico (il caso estrae i nomi delle tabelle con un LLM), separando `R`, `G`, `d`,
`c`, `r`, `e` e `f`/`b`, e confrontare il risultato con numeri pubblici.

## In breve

| Voce | Valore |
|---|---|
| Modello | `retrieve -> generate -> validate -> correct`; parametri `R, G, G0, d_g, d_r, c, k, r, e, f, b` |
| Forma chiusa | quattro termini additivi, catena di Markov assorbente per errore ([`code/ceiling.py`](code/ceiling.py)) |
| Test a risposta nota | 4 insiemi di parametri x 2 seed x 200.000 domande, abs(z) max = 2,186 |
| Evidenza pubblica | Tabella 2 di arXiv:2507.14372 (13 configurazioni), Sezioni 3.3.4 e 4 |
| Numeri pubblicati | aggregati in [`output/results.json`](output/results.json); una selezione è verificata con asserzioni in [`tests/test_paper_numbers.py`](tests/test_paper_numbers.py) |
| Sigillo | `environment -> code -> data -> scores -> figures`, alberi di Merkle RFC 6962 collegati in un'unica radice |

## Guardalo in azione

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/demo/verify-dark.gif">
  <img alt="Terminale: la verifica del sigillo stampa la radice e la testa della catena verificate, e la replicazione termina con run_all: GREEN." src="assets/demo/verify-light.gif" width="100%">
</picture>

## Avvio rapido

```bash
python3 -m venv .venv && . .venv/bin/activate
python -m pip install -r requirements.txt
python make_provenance.py --verify   # integrità del sigillo versionato
python run_all.py                    # replicazione: rigenera, confronta, testa, verifica
```

Fine attesa di `python run_all.py` (puntini di pytest e righe "wrote" omessi):

```text
[OK] results (0 s)
[OK] figures (pt) (1 s)
[OK] figures (en) (1 s)
[SAME] results.json
[SAME] figures/fig_anatomy_pt.png
  ... (gli altri quindici file di figura: SAME, o WARN per qualsiasi byte diverso)
[OK] tests (1 s)
[OK] chain verified: root <64 hex> · chain_head <64 hex>
[OK] provenance verify (0 s)
run_all: GREEN
```

## Risultati

L'errore silenzioso `S` (compila, senza voto 4+) è limitato dai totali pubblicati `C` (compila) e
`Q` (voto 4+): `max(0, C - Q) <= S <= min(C, 100 - Q)`. Con `C >= Q` (ogni riga qui sotto) il limite inferiore è uguale a `S` solo se ogni
query con voto 4+ compila; gli intervalli sono calcolati sugli interi stampati. Ammettendo
l'arrotondamento di ciascun totale, l'intervallo di B.3 è 47-53,5. `S` non è `U`. Se
ogni query non segnalata compila, allora `100 U <= C` (`C` è una percentuale, `U` una frazione) e la parte di `U` senza
voto 4+ sta dentro `S`; la parte che il giudice valuta 4+ non è misurata, quindi i totali non danno un limite superiore
più stretto per `U`.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/chart-it-dark.svg">
  <img alt="Quota delle query (%) senza e con il correttore: B.2 compila 76, voto 4+ 47; B.3 compila 95, voto 4+ 47." src="assets/brand/chart-it-light.svg" width="100%">
</picture>

| Passo (Chen et al., 2025, Tabella 2) | Compila `C` | Voto 4+ `Q` | Intervallo identificato di `S` |
|---|---|---|---|
| B.2, senza il correttore di query | 76 | 47 | 29-53 |
| B.3, con il correttore di query | 95 | 47 | 48-53 |
| A.1, solo schemi | 88 | 9 | 79-88 |
| A.4, con cluster, attributi ed esempi | 96 | 49 | 47-51 |

La variazione di `S` da B.2 a B.3 sta tra -5 e +24 punti sugli interi stampati, e tra -6,5 e +25,5 con
l'arrotondamento: i totali sono compatibili con un correttore che trasforma errori
visibili in silenziosi, con nessun cambiamento e con un calo. `0` punti è la differenza tra due interi pubblicati, non
prova di effetto assente. Incrociare compilazione e voto in ciascuna configurazione identificherebbe la variazione di `S`;
seguire ogni domanda in entrambe identificherebbe le singole transizioni. L'articolo originale non pubblica né l'una né
l'altra cosa. Nelle 13 configurazioni, la correlazione del compilare con la quota con voto 4+ è 0,27, e quella del recall
delle tabelle 0,91; le configurazioni condividono componenti, quindi il dato è descrittivo.

![Ablazione pubblicata con l'intervallo identificato dell'errore silenzioso](output/figures/fig_ablation_en.png)

Scenario illustrativo del modello (`R = 0,78`, `G = 0,60`, `G0 = 0`, `d_g = 0,45`, `d_r = 0,60`,
`r = 0,30`; `R` è scelto vicino al recall delle tabelle della configurazione completa solo come orientamento, una
grandezza diversa dal recuperare tutte le tabelle necessarie):

| Grandezza | Valore |
|---|---|
| Senza correzione | 0,4680 |
| Tetto `1 - U` (con ritorno al recupero) | 0,7404 |
| Tetto della pipeline lineare (`r = 0`) | 0,6084 |
| Correttore semantico (`c = 0,50`, `e = 0,05`), `k = 2` | 0,6054 |
| Correttore solo di compilazione (`c = 0,03`, `e = 0,90`), `k = 2` | 0,4738 |
| Correttore solo di compilazione con falsi positivi (`f = 0,10`, `b = 0,50`): miglior `k` da 0 a 20 | 0 |

L'ultima riga vale solo per quel correttore: con gli stessi falsi positivi, un correttore semantico guadagna a ogni round
(0,4680 a `k = 0`, 0,5346 a `k = 1`, 0,6689 a `k = 20`). In generale il miglior numero di round può essere finito o non esistere
([`docs/THEORY.md`](docs/THEORY.md), Corollario 3).

![Modello: accuratezza per round di correzione](output/figures/fig_ceiling_en.png)

Le figure sigillate esistono solo in inglese e portoghese (`output/figures/*_en.*`, `*_pt.*`), in PNG e SVG; qui si mostrano quelle inglesi.
Le altre due sono l'intuizione del tetto (`fig_anatomy`: ciò che vede il validatore) e il flusso di scrittura delle query del
caso con i controlli proposti (`fig_architecture`); l'affermazione dietro ciascuna è nella docstring di
[`scripts/make_figures.py`](scripts/make_figures.py).

## Che cosa si afferma e che cosa no

| Affermato | Non affermato | Congelato |
|---|---|---|
| La Proposizione 1 e i suoi corollari valgono nel modello dichiarato | Che un sistema di produzione sia descritto dal modello, o che il suo validatore non riesamini mai una query accettata | `output/results.json` e `output/figures/`, sigillati |
| L'aritmetica della Tabella 2 è quella stampata; gli intervalli identificati ne discendono senza ipotesi aggiuntive | Che i dati provino il meccanismo o lo distinguano da altre spiegazioni, o che il correttore sia la causa (un'esecuzione, un giudice, senza intervalli) | `data/linkedin_ablation.json` (valori copiati dalla pagina, con l'hash del PDF) |
| Il modello separa `R`, `G`, `d`, `c`, `r`, `e`, `f`/`b` | Che i parametri degli scenari stimino il caso, o che l'idea di un tetto di copertura sia nuova | Il sigillo di `runs/` |

## Integrità

Un'unica catena SHA-256 sigilla ambiente, codice, dati, punteggi e figure; un byte alterato cambia
la radice. Ricalcolala dal disco in qualsiasi momento:

```bash
python make_provenance.py --verify
```

Il comando stampa la radice dell'esecuzione attuale, `v0.1.2`, cioè il campo `root` di `runs/v0.1.2/manifest.json`.
L'articolo usa i numeri di `v0.1.0`, il cui registro resta in `runs/`. Le figure di `output/figures/` sono nel
sigillo; il README, le immagini di `assets/` e le note di teoria no, e i test verificano numeri selezionati al loro
interno.

La verifica mostra che i file corrispondono alla radice registrata; non è una prova esterna della data, e una riscrittura
coerente di file, manifesto e catena la supererebbe comunque, quindi la radice va ancorata fuori dal repository.
L'archivio di Zenodo lo fa per `v0.1.0`; `v0.1.2` non è ancora in nessuna versione pubblicata. Il meccanismo, ciò che prova e ciò che non prova sono in
[`REPRODUCIBILITY.md`](REPRODUCIBILITY.md); la decisione che ha lasciato il README fuori dal sigillo è
[`docs/adr/0004-readme-and-brand-assets-outside-the-seal.md`](docs/adr/0004-readme-and-brand-assets-outside-the-seal.md).

## Struttura

```text
code/                 modello (ceiling.py), simulazione (simulate.py), risultati (analysis.py),
                      strumenti di provenienza incorporati (provenance_chain.py, freeze_env.py)
scripts/              make_figures.py (mappa delle affermazioni nella docstring)
data/                 linkedin_ablation.json (Tabella 2 e Sezioni 3.3.4 e 4, con localizzatore)
docs/                 THEORY.md (enunciati, dimostrazioni, ambito); paper/ (l'articolo presentato, PDF e
                      DOCX, con SHA256SUMS); adr/ (decisioni)
output/               results.json, figures/ (pt e en, PNG e SVG)
assets/brand/         immagini del README in cinque lingue, disegnate dai dati, e i loro test
assets/demo/          registrazioni del terminale (script vhs e GIF)
runs/                 manifesto sigillato, sha256sums.txt, CHAIN.jsonl
configs/stages.json   le fasi della catena
tests/                valori numerici verificati con asserzioni, test a risposta nota, disgiunzione delle fasi, numeri dei README, più
                      verifiche di proprietà parametrizzate della proposizione su una griglia di parametri
run_all.py            punto di ingresso unico; make_provenance.py costruisce e verifica il sigillo
```

## Crediti

**Carlos Ulisses Flores**, Codex Hash Research Laboratory

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/lab-lockup-dark.png">
  <img alt="Codex Hash Research Laboratory" src="assets/brand/lab-lockup-light.png" width="300">
</picture>

[![ORCID](https://img.shields.io/badge/ORCID-0000--0002--6034--7765-a6ce39.svg)](https://orcid.org/0000-0002-6034-7765)
[![Website](https://img.shields.io/badge/web-ulissesflores.com-informational.svg)](https://ulissesflores.com) ·
[Pagina di questo repository](https://ulissesflores.com/it/repositorios/self-correction-ceiling)
[![Lattes](https://img.shields.io/badge/Lattes-6905246706890561-blue.svg)](http://lattes.cnpq.br/6905246706890561)

## Citazione

Cita il DOI di concetto, [10.5281/zenodo.24041990](https://doi.org/10.5281/zenodo.24041990), che copre tutte le versioni e rimanda alla
versione più recente:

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

Il DOI di concetto è quello da citare per il progetto; ogni versione ha anche il proprio DOI di versione,
elencato nel record di Zenodo (l'archivio della `0.1.0-rc1` è [10.5281/zenodo.24041991](https://doi.org/10.5281/zenodo.24041991)). Metadati leggibili da macchina:
[`CITATION.cff`](CITATION.cff), [`codemeta.json`](codemeta.json), [`.zenodo.json`](.zenodo.json).

## Licenza

Doppia: codice sotto [Apache-2.0](LICENSE) (`LICENSES/Apache-2.0.txt`); testo, figure e dati
dell'autore sotto [CC BY 4.0](LICENSES/CC-BY-4.0.txt). Il materiale di terzi conserva i propri termini: le cifre trascritte
da Chen et al. (2025) e l'emblema dell'università sulla copertina dell'articolo. Il marchio del laboratorio non è coperto
da nessuna delle due licenze. Vedi [`NOTICE`](NOTICE).

## Riferimenti di ancoraggio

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

## Nota di correzione

**2026-12-22.** Le versioni 0.1.0 e 0.1.1 dicevano che almeno il 94,74% delle query passate a compilare non è passato a un voto 4+; con l'arrotondamento, 94,44%, se nessun voto 4+ è andato perso e nessuna query ha smesso di compilare. Corretti anche tre casi numerici estremi nell'esecuzione `v0.1.2`; nessun altro numero pubblicato cambia. Vedi [`ERRATA.md`](ERRATA.md).
