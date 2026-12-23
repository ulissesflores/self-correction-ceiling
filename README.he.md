<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/banner-he-dark.svg">
  <img alt="באבלציה הציבורית של בוט טקסט ל-SQL, שיעור הקומפילציה גבוה ב-19 נקודות עם מתקן השאילתות; שיעור הציון 4 ומעלה שונה ב-0." src="assets/brand/banner-he-light.svg" width="100%">
</picture>

[English](README.md) · [Português (Brasil)](README.pt-BR.md) · [Español](README.es.md) · [Italiano](README.it.md) · **עברית**

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24041990.svg)](https://doi.org/10.5281/zenodo.24041990)
[![רישיון הקוד: Apache-2.0](https://img.shields.io/badge/code-Apache--2.0-blue.svg)](LICENSE)
[![רישיון התוכן: CC BY 4.0](https://img.shields.io/badge/content-CC%20BY%204.0-lightgrey.svg)](LICENSES/CC-BY-4.0.txt)
[![Python](https://img.shields.io/badge/python-%E2%89%A53.11-blue.svg)](.github/workflows/ci.yml)
[![בדיקות](https://img.shields.io/badge/tests-selected_numbers_asserted-brightgreen.svg)](tests/test_paper_numbers.py)
[![תיעוד המקור](https://img.shields.io/badge/reproducible-SHA--256_chain-success.svg)](REPRODUCIBILITY.md)
[![OpenSSF Best Practices](https://www.bestpractices.dev/projects/18559/badge)](https://www.bestpractices.dev/projects/18559)

`0.1.1` · DOI משותף לכל הגרסאות ⁦[10.5281/zenodo.24041990](https://doi.org/10.5281/zenodo.24041990)⁩ · [github.com/ulissesflores/self-correction-ceiling](https://github.com/ulissesflores/self-correction-ceiling)

</div>

> [!IMPORTANT]
> **ממצא.** באבלציה הציבורית של LinkedIn SQL Bot (Chen ואחרים, ⁦2025⁩, טבלה ⁦2⁩; הרצה אחת, שופט LLM אחד, בלי רווחי סמך), שיעור השאילתות שמתקמפלות גבוה ב-**⁦19⁩ נקודות** עם מתקן השאילתות, ושיעור הציון ⁦4⁩ ומעלה שונה ב-**⁦0⁩**. השגיאה השקטה (שאילתה שמתקמפלת בלי ציון ⁦4⁩ ומעלה) אינה נצפית. המספרים השלמים שהודפסו ממקמים אותה ב-**⁦48-53%⁩** מהשאלות כשהמתקן פועל. הם אינם אומרים מה גרם המתקן, ואינם מבדילים את מודל התקרה מהסברים אחרים.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/cards-he-dark.svg">
  <img alt="+19 נקודות בשיעור הקומפילציה: 95% עם המתקן, 76% בלעדיו; 0 נקודות בשיעור הציון 4 ומעלה: 47% עם המתקן, 47% בלעדיו; 48-53% שגיאה שקטה עם המתקן: חסם, לא מדידה (29-53% בלעדיו); 0.27 מתאם בין קומפילציה לציון 4 ומעלה; בין אחזור טבלאות לציון זה: 0.91." src="assets/brand/cards-he-light.svg" width="100%">
</picture>

<div dir="rtl">

המאגר הזה הוא חבילת הליווי של מחקר על תקרת הדיוק של צינורות סוכנים מטקסט ל-SQL. הוא כולל את המודל בצורה סגורה עם הוכחות, סימולציית מונטה קרלו המשמשת בדיקת תשובה ידועה שלו, את האריתמטיקה של האבלציה הציבורית, ארבעה איורים דו-לשוניים ושרשרת מקוריות ⁦SHA-256⁩. תרחישי המודל **להמחשה בלבד**: הם אינם מכוילים למקרה.

**המאמר.** מחקר המקרה שנכתב עם החבילה הזו (בפורטוגזית בלבד, APA ⁦7⁩; ⁦*O teto da autocorreção: o que o validador não vê no SQL Bot multiagente do LinkedIn*⁩) הוגש ב-⁦2026-11-07⁩ לקורס MIT ⁦509⁩ בהנדסת בינה מלאכותית של American Global Tech University, והוא נמצא ב-⁦[`docs/paper/`](docs/paper/)⁩ בדיוק כפי שהוגש: [PDF](docs/paper/flores-2026-teto-da-autocorrecao.pdf) (⁦SHA-256⁩ `554e403d93edbb3f…`) ו-[DOCX](docs/paper/flores-2026-teto-da-autocorrecao.docx) המקורי; הגיבובים המלאים ב-⁦[`docs/paper/SHA256SUMS`](docs/paper/SHA256SUMS)⁩. המספרים בו הם של ההרצה החתומה `runs/v0.1.0`. עדיין אין מהדורה בשפה אחרת.

## מה זה תורם

1. **תקרה בולעת לצינור עם מאמת בעיקר דטרמיניסטי.** אם שאילתה שהמאמת אינו מסמן מתקבלת סופית ויש מסלול חזרה לאחזור (`r > 0`), אז בלי השתקה ובלי השחתה `A <= 1 - U`, כאשר `U = R(1-G)(1-d_g) + (1-R)(1-G0)(1-d_r)` (טענה ⁦1⁩). החסם דורש רק את כלל הקבלה; כדי ש-`A` *יתקרב* ל-`1 - U` נדרשת גם הסתברות חיובית לתיקון בכל מחלקת שגיאה מסומנת שקיימת. מסקנות: בלי השתקה ובלי השחתה, המתקן `(c, k)` קובע את המהירות ולא את התקרה; בלי חזרה לאחזור התקרה יורדת ל-`R[G + (1-G)d_g] + (1-R)G0`; עם השתקה `e > 0` הגבול הוא `c/(c+e)` משגיאות היצירה המסומנות ו-`rc/(rc+e)` משגיאות האחזור המסומנות, ולכן הדיוק נשאר מתחת לתקרה בכל פעם שיש שגיאה מסומנת שהמתקן יכול להגיע אליה; עם חיוביים כוזבים (`f b > 0`) יותר סבבים עלולים להוריד את הדיוק; וזהות הטרוגניות `E[A] - A(E[R], E[G]) = Cov(R, G)(S - d_g F)`. ראו ⁦[`docs/THEORY.md`](docs/THEORY.md)⁩.
2. **בדיקת תשובה ידועה.** סימולציה ברמת האירוע, שאינה קוראת לצורה הסגורה, מסכימה איתה בתוך שגיאת הדגימה ב-⁦8⁩ הרצות (abs(z) מרבי = ⁦2.186⁩; ארבעת התרחישים חולקים שני זרעים, ולכן אלה אינם שמונה ניסויים בלתי תלויים). היא בודקת את האלגברה ולא מערכת ייצור.
3. **עימות עם מספרים ציבוריים.** האריתמטיקה של טבלה ⁦2⁩ אצל Chen ואחרים (⁦2025⁩), נקראת דרך המודל, עם ההנחות והמגבלות מוצהרות (⁦[`data/linkedin_ablation.json`](data/linkedin_ablation.json)⁩).

**המצב בספרות.** מודל הדיוק אחרי תיקון והרעיון של תקרה שנקבעת לפי כיסוי כבר קיימים: Yang ואחרים (⁦2025⁩, EMNLP, [doi:⁦10.18653⁩/v1/⁦2025⁩.emnlp-main.685](https://doi.org/10.18653/v1/2025.emnlp-main.685)), Reitich (⁦2026⁩, [arXiv:⁦2604.18245⁩](https://arxiv.org/abs/2604.18245)), Maamari ואחרים (⁦2024⁩, סדנת Table Representation Learning ב-NeurIPS, [arXiv:⁦2408.07702⁩](https://arxiv.org/abs/2408.07702)) ובמהימנות, לכיסוי, Arnold (⁦1973⁩, [doi:⁦10.1109⁩/T-C.1973.223703](https://doi.org/10.1109/T-C.1973.223703)). התרומה היא לממש ולהרכיב אותם לטקסט ל-SQL רב-סוכנים עם מאמת בעיקר דטרמיניסטי (במערכת שנחקרה, שמות הטבלאות מחולצים בעזרת LLM), תוך הפרדת `R`, `G`, `d`, `c`, `r`, `e` ו-`f`/`b`, ולעמת את התוצאה עם מספרים ציבוריים.

## במבט מהיר

</div>

| פריט | ערך |
|---|---|
| מודל | `retrieve -> generate -> validate -> correct`; פרמטרים `R, G, G0, d_g, d_r, c, k, r, e, f, b` |
| צורה סגורה | ארבעה מחוברים, שרשרת מרקוב בולעת לכל שגיאה ([`code/ceiling.py`](code/ceiling.py)) |
| בדיקת תשובה ידועה | 4 קבוצות פרמטרים x 2 זרעים x 200,000 שאלות, abs(z) מרבי = 2.186 |
| ראיה ציבורית | טבלה 2 של arXiv:2507.14372 (13 תצורות), סעיפים 3.3.4 ו-4 |
| מספרים שפורסמו | מצוברים ב-[`output/results.json`](output/results.json); מבחר מהם נבדק באמצעות טענות (assert) ב-[`tests/test_paper_numbers.py`](tests/test_paper_numbers.py) |
| חותם | `environment -> code -> data -> scores -> figures`, עצי מרקל RFC 6962 מקושרים לשורש אחד |

<div dir="rtl">

## ראו את זה בפעולה

</div>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/demo/verify-dark.gif">
  <img alt="מסוף: בדיקת החותם מדפיסה את השורש וראש השרשרת שאומתו, וההרצה החוזרת מסתיימת ב-run_all: GREEN." src="assets/demo/verify-light.gif" width="100%">
</picture>

<div dir="rtl">

## התחלה מהירה

</div>

<div dir="ltr">

```bash
python3 -m venv .venv && . .venv/bin/activate
python -m pip install -r requirements.txt
python make_provenance.py --verify   # integrity of the committed seal
python run_all.py                    # replication: regenerate, compare, test, verify
```

</div>

<div dir="rtl">

סוף הפלט הצפוי של `python run_all.py` (נקודות pytest ושורות "wrote" הושמטו):

</div>

<div dir="ltr">

```text
[OK] results (0 s)
[OK] figures (pt) (1 s)
[OK] figures (en) (1 s)
[SAME] results.json
[SAME] figures/fig_anatomy_pt.png
  ... (the other fifteen figure files: SAME, or WARN on any byte difference)
[OK] tests (1 s)
[OK] chain verified: root <64 hex> · chain_head <64 hex>
[OK] provenance verify (0 s)
run_all: GREEN
```

</div>

<div dir="rtl">

## תוצאות

השגיאה השקטה `S` (מתקמפלת, בלי ציון ⁦4⁩ ומעלה) חסומה בסכומים שפורסמו `C` (מתקמפלות) ו-`Q` (ציון ⁦4⁩ ומעלה): `max(0, C - Q) <= S <= min(C, 100 - Q)`. כאשר `C >= Q` (כל שורה בהמשך) החסם התחתון שווה ל-`S` רק אם כל שאילתה בציון ⁦4⁩ ומעלה מתקמפלת; הטווחים מחושבים על המספרים השלמים שהודפסו. בהתחשב בעיגול של כל סכום, הטווח של B.3 הוא ⁦47-53.5⁩. `S` אינה `U`. אם כל שאילתה שלא סומנה מתקמפלת, אז `100 U <= C` (`C` הוא אחוז, `U` שבר), והחלק של `U` בלי ציון ⁦4⁩ ומעלה נמצא בתוך `S`; החלק שהשופט מדרג ב-⁦4⁩ ומעלה אינו נמדד, ולכן הסכומים אינם נותנים חסם עליון הדוק יותר ל-`U`.

</div>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/chart-he-dark.svg">
  <img alt="שיעור השאילתות (%) בלי המתקן ועם המתקן: B.2 מתקמפלות 76, ציון 4 ומעלה 47; B.3 מתקמפלות 95, ציון 4 ומעלה 47." src="assets/brand/chart-he-light.svg" width="100%">
</picture>

| שלב (Chen ואחרים, 2025, טבלה 2) | מתקמפלות `C` | ציון 4 ומעלה `Q` | טווח מזוהה של `S` |
|---|---:|---:|---:|
| B.2, בלי מתקן השאילתות | 76 | 47 | 29-53 |
| B.3, עם מתקן השאילתות | 95 | 47 | 48-53 |
| A.1, סכמות בלבד | 88 | 9 | 79-88 |
| A.4, עם אשכולות, מאפיינים ודוגמאות | 96 | 49 | 47-51 |

<div dir="rtl">

השינוי ב-`S` מ-B.2 ל-B.3 נמצא בין ⁦-5⁩ לבין ⁦+24⁩ נקודות לפי המספרים השלמים שהודפסו, ובין ⁦-6.5⁩ לבין ⁦+25.5⁩ בהתחשב בעיגול: הסכומים מתיישבים עם מתקן שהופך שגיאות גלויות לשקטות, עם היעדר שינוי ועם ירידה. ההפרש של `0` נקודות הוא בין שני מספרים שלמים שפורסמו, ולא הוכחה להיעדר השפעה. הצלבה של קומפילציה וציון בכל תצורה הייתה מזהה את השינוי ב-`S`; מעקב אחרי כל שאלה בשתי התצורות היה מזהה את המעברים הבודדים. המאמר המקורי אינו מפרסם אף אחד מהם. על פני ⁦13⁩ התצורות, הקומפילציה מתואמת ⁦0.27⁩ עם שיעור הציון ⁦4⁩ ומעלה, ואחזור הטבלאות ⁦0.91⁩; לתצורות יש רכיבים משותפים, ולכן זהו נתון תיאורי.

</div>

![האבלציה שפורסמה עם הטווח המזוהה של השגיאה השקטה](output/figures/fig_ablation_en.png)

<div dir="rtl">

תרחיש להמחשה של המודל (`R = 0.78`, `G = 0.60`, `G0 = 0`, `d_g = 0.45`, `d_r = 0.60`, `r = 0.30`; `R` נבחר קרוב לשיעור אחזור הטבלאות של התצורה המלאה רק לצורך התמצאות, והוא גודל שונה מאחזור כל הטבלאות הנדרשות):

</div>

| גודל | ערך |
|---|---|
| בלי תיקון | 0.4680 |
| תקרה `1 - U` (עם חזרה לאחזור) | 0.7404 |
| תקרה של הצינור הליניארי (`r = 0`) | 0.6084 |
| מתקן סמנטי (`c = 0.50`, `e = 0.05`), `k = 2` | 0.6054 |
| מתקן קומפילציה בלבד (`c = 0.03`, `e = 0.90`), `k = 2` | 0.4738 |
| מתקן קומפילציה בלבד עם חיוביים כוזבים (`f = 0.10`, `b = 0.50`): ה-`k` הטוב ביותר בין 0 ל-20 | 0 |

<div dir="rtl">

השורה האחרונה נכונה רק למתקן הזה: עם אותם חיוביים כוזבים, מתקן סמנטי מרוויח מכל סבב (⁦0.4680⁩ ב-`k = 0`, ⁦0.5346⁩ ב-`k = 1`, ⁦0.6689⁩ ב-`k = 20`). באופן כללי מספר הסבבים הטוב ביותר יכול להיות סופי ויכול שלא להתקיים כלל (⁦[`docs/THEORY.md`](docs/THEORY.md)⁩, מסקנה ⁦3⁩).

</div>

![המודל: דיוק לפי סבבי תיקון](output/figures/fig_ceiling_en.png)

<div dir="rtl">

האיורים החתומים קיימים רק באנגלית ובפורטוגזית (`output/figures/*_en.*`, `*_pt.*`), ב-PNG וב-SVG; כאן מוצגים האנגליים. שני האחרים הם האינטואיציה של התקרה (`fig_anatomy`: מה המאמת רואה) וזרימת כתיבת השאילתות של המקרה עם הבקרות המוצעות (`fig_architecture`); הטענה שמאחורי כל אחד מהם נמצאת ב-docstring של ⁦[`scripts/make_figures.py`](scripts/make_figures.py)⁩.

## מה נטען ומה לא

</div>

| נטען | לא נטען | קפוא |
|---|---|---|
| טענה 1 ומסקנותיה נכונות במודל המוצהר | שמערכת ייצור כלשהי מתוארת על ידי המודל, או שהמאמת שלה לעולם אינו בודק מחדש שאילתה שהתקבלה | `output/results.json` ו-`output/figures/`, חתומים |
| האריתמטיקה של טבלה 2 היא כפי שהודפסה; הטווחים המזוהים נובעים ממנה בלי הנחות נוספות | שהנתונים מוכיחים את המנגנון או מבדילים אותו מהסברים אחרים, או שהמתקן הוא הסיבה (הרצה אחת, שופט אחד, בלי רווחי סמך) | `data/linkedin_ablation.json` (ערכים שהועתקו מהעמוד, עם גיבוב ה-PDF) |
| המודל מפריד בין `R`, `G`, `d`, `c`, `r`, `e`, `f`/`b` | שפרמטרי התרחישים מעריכים את המקרה, או שהרעיון של תקרת כיסוי חדש | החותם של `runs/` |

<div dir="rtl">

## שלמות

שרשרת ⁦SHA-256⁩ אחת חותמת סביבה, קוד, נתונים, ציונים ואיורים; בית אחד ששונה משנה את השורש. אפשר לחשב אותו מחדש מהדיסק בכל עת:

</div>

<div dir="ltr">

```bash
python make_provenance.py --verify
```

</div>

<div dir="rtl">

הפקודה מדפיסה את השורש של ההרצה הנוכחית, `v0.1.2`, שהוא השדה `root` ב-`runs/v0.1.2/manifest.json`. המאמר משתמש במספרים של `v0.1.0`, שהרישום שלה נשמר ב-`runs/`. האיורים ב-`output/figures/` נמצאים בחותם; ה-README, התמונות ב-`assets/` והערות התאוריה אינם בו, ובדיקות בודקות מספרים נבחרים בהם.

האימות מראה שהקבצים תואמים לשורש הרשום; הוא אינו מספק הוכחה חיצונית לתאריך, וכתיבה מחדש עקבית של הקבצים, המניפסט והשרשרת הייתה עוברת אימות גם היא, ולכן יש לעגן את השורש מחוץ למאגר. הארכיון ב-Zenodo עושה זאת עבור `v0.1.0`; `v0.1.2` עדיין אינה חלק משום גרסה שפורסמה. המנגנון, מה הוא מוכיח ומה לא, מפורטים ב-⁦[`REPRODUCIBILITY.md`](REPRODUCIBILITY.md)⁩; ההחלטה שהשאירה את ה-README מחוץ לחותם היא ⁦[`docs/adr/0004-readme-and-brand-assets-outside-the-seal.md`](docs/adr/0004-readme-and-brand-assets-outside-the-seal.md)⁩.

## מבנה המאגר

</div>

<div dir="ltr">

```text
code/                 model (ceiling.py), simulation (simulate.py), results (analysis.py),
                      vendored provenance tooling (provenance_chain.py, freeze_env.py)
scripts/              make_figures.py (claim map in the docstring)
data/                 linkedin_ablation.json (Table 2 and Sections 3.3.4 and 4, with locator)
docs/                 THEORY.md (statements, proofs, scope); paper/ (the submitted paper, PDF and
                      DOCX, with SHA256SUMS); adr/ (decisions)
output/               results.json, figures/ (pt and en, PNG and SVG)
assets/brand/         README pictures in five languages, drawn from the data, and their tests
assets/demo/          terminal recordings (vhs tapes and GIFs)
runs/                 sealed manifest, sha256sums.txt, CHAIN.jsonl
configs/stages.json   the stages of the chain
tests/                numbers asserted, known-answer test, stage disjointness, README numbers, plus
                      parametrized property checks of the proposition over a parameter grid
run_all.py            single entry point; make_provenance.py builds and verifies the seal
```

</div>

<div dir="rtl">

## קרדיט

**Carlos Ulisses Flores**, Codex Hash Research Laboratory

</div>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/lab-lockup-dark.png">
  <img alt="Codex Hash Research Laboratory" src="assets/brand/lab-lockup-light.png" width="300">
</picture>

[![ORCID](https://img.shields.io/badge/ORCID-0000--0002--6034--7765-a6ce39.svg)](https://orcid.org/0000-0002-6034-7765)
[![Website](https://img.shields.io/badge/web-ulissesflores.com-informational.svg)](https://ulissesflores.com) ·
[העמוד של מאגר זה](https://ulissesflores.com/he/repositorios/self-correction-ceiling)
[![Lattes](https://img.shields.io/badge/Lattes-6905246706890561-blue.svg)](http://lattes.cnpq.br/6905246706890561)

<div dir="rtl">

## ציטוט

יש לצטט את ה-DOI המשותף לכל הגרסאות, ⁦[10.5281/zenodo.24041990](https://doi.org/10.5281/zenodo.24041990)⁩, שמפנה תמיד לגרסה האחרונה:

</div>

<div dir="ltr">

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

</div>

<div dir="rtl">

ה-DOI המשותף לכל הגרסאות הוא זה שמצטטים עבור הפרויקט; לכל גרסה יש גם DOI משלה, הרשום ברשומת Zenodo (ארכיון `0.1.0-rc1` הוא ⁦[10.5281/zenodo.24041991](https://doi.org/10.5281/zenodo.24041991)⁩). מטא-נתונים לקריאת מכונה: ⁦[`CITATION.cff`](CITATION.cff)⁩, ⁦[`codemeta.json`](codemeta.json)⁩, ⁦[`.zenodo.json`](.zenodo.json)⁩.

## רישיון

כפול: הקוד תחת [⁦Apache-2.0⁩](LICENSE) (`LICENSES/Apache-2.0.txt`); הטקסט, האיורים והנתונים של המחבר תחת [⁦CC BY 4.0⁩](LICENSES/CC-BY-4.0.txt). חומר של צד שלישי שומר על תנאיו: המספרים שהועתקו מ-Chen ואחרים (⁦2025⁩) וסמל האוניברסיטה בשער המאמר. סימן המעבדה אינו מכוסה באף אחד משני הרישיונות. ראו ⁦[`NOTICE`](NOTICE)⁩.

## מקורות עוגן

- Chen, A., et al. (⁦2025⁩). Text-to-SQL for enterprise data analytics. [arXiv:⁦2507.14372⁩](https://doi.org/10.48550/arXiv.2507.14372).
- Yang, Z., Zhang, Y., Wang, Y., Xu, Z., Lin, J., & Sui, Z. (⁦2025⁩). A probabilistic inference scaling theory for LLM self-correction. *Proceedings of EMNLP ⁦2025⁩*, ⁦13573-13587⁩. [doi:⁦10.18653⁩/v1/⁦2025⁩.emnlp-main.685](https://doi.org/10.18653/v1/2025.emnlp-main.685).
- Reitich, F. (⁦2026⁩). Correction and corruption: a two-rate view of error flow in LLM protocols. [arXiv:⁦2604.18245⁩](https://arxiv.org/abs/2604.18245).
- Maamari, K., Abubaker, F., Jaroslawicz, D., & Mhedhbi, A. (⁦2024⁩). The death of schema linking? Text-to-SQL in the age of well-reasoned language models. Table Representation Learning workshop, NeurIPS ⁦2024⁩. [arXiv:⁦2408.07702⁩](https://arxiv.org/abs/2408.07702).
- Arnold, T. F. (⁦1973⁩). The concept of coverage and its effect on the reliability model of a repairable system. *IEEE Transactions on Computers*, C-⁦22⁩. [doi:⁦10.1109⁩/T-C.1973.223703](https://doi.org/10.1109/T-C.1973.223703).

## הערת תיקון

**⁦2026-12-22⁩.** הגרסאות ⁦0.1.0⁩ ו-⁦0.1.1⁩ אמרו שלפחות ⁦94.74%⁩ מהשאילתות שהתחילו להתקמפל לא עברו לציון ⁦4⁩ ומעלה; בהתחשב בעיגול זה ⁦94.44%⁩, אם אף ציון כזה לא אבד ואף שאילתה לא הפסיקה להתקמפל. בהרצה `v0.1.2` תוקנו גם שלושה מקרי קצה מספריים; שום מספר אחר שפורסם אינו משתנה. ראו [`ERRATA.md`](ERRATA.md).

</div>
