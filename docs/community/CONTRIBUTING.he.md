<!--
SPDX-License-Identifier: CC-BY-4.0
SPDX-FileCopyrightText: 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
-->

# איך לתרום

[English](../../CONTRIBUTING.md) · [Português (Brasil)](CONTRIBUTING.pt-BR.md) · [Español](CONTRIBUTING.es.md) · [Italiano](CONTRIBUTING.it.md) · **עברית**

תודה על ההתעניינות. זהו מאגר מחקר שהמספרים שפורסמו בו חתומים בחותם, ולכן כמה כללים שונים מאלה של פרויקט רגיל.

## הכנה

```bash
python -m pip install -r requirements.txt   # Python 3.11, 3.12 or 3.13
python make_provenance.py --verify && python run_all.py
pip install ruff interrogate   # only for the lint step of the gate
```

## שער האיכות

כל שינוי חייב לעבור בהצלחה את כל הבדיקות הבאות (אלו הבדיקות שמערכת ה־CI מריצה):

```bash
python make_provenance.py --verify && \
python run_all.py && \
ruff format --check . && ruff check . && \
interrogate -c pyproject.toml code scripts tests run_all.py make_provenance.py
```

## כללים

1. **כל מספר שפורסם מאומת באמצעות בדיקה.** אם מספר משתנה, שנו את הבדיקה והסבירו את הסיבה ב-pull request. פונקציונליות חדשה (סקריפט, בדיקת אימות, ניתוח) מגיעה עם בדיקה ב-`tests/`, שנוספה באותו pull request; ה-CI מריץ את הסוויטה בכל pull request.
2. **לעולם אל תערכו קובץ קפוא.** קפואים: `env.json`, `output/`, `runs/`, `data/linkedin_ablation.json`, `docs/paper/`. יש לפרסם כל תיקון בהודעת תיקון מתוארכת (erratum) או בגרסה חדשה, בלי לשנות את המקור.
3. **בדקו את החותם לפני השינוי ואחריו** באמצעות `python make_provenance.py --verify`. קבצים תחת החותם: 33, רשומים ב-`runs/v0.1.0/manifest.json`. תחת החותם: `env.json`, `output/`, `data/linkedin_ablation.json`. קפואים לפי כלל זה בלבד, ולכן שינוי בהם לא יגרום לכישלון הבדיקה: `runs/` (קבצים חתומים: 0 מתוך 3), `docs/paper/` (קבצים חתומים: 0 מתוך 3); התיקייה `.github/` וקובצי הקהילה נמצאים מחוץ לו; אם קובץ חתום חייב להשתנות, ציינו זאת ב-pull request, כי הדבר מחייב חותם חדש וגרסה חדשה.
4. **אין מידע פרטי.** אין נתיבים אישיים, אסימונים (tokens) או כתובות דוא"ל פרטיות; החריג היחיד הוא המטא-נתונים הציבוריים של המחבר.
5. **יש לתעד כל החלטה במסמך ADR** ממוספר ומתוארך בתיקייה `docs/adr/`. אין לשכתב את המסמך לעולם.

## מה מתקבל בברכה

אפשר לפתוח issue ציבורי בנוגע לפקודה מהתיעוד שנכשלת, לבדיקת שלמות שנכשלת בעותק שלא שונה, למספר שפורסם ואינו תואם לפלט שלו, לבעיית תלויות או למחלוקת מדעית או עריכתית.

## Pull requests

תארו במספר שורות מה השתנה ומדוע. שמרו על commits קטנים; הודעות ה-commit באנגלית, בציווי, עם כותרת של 50 תווים לכל היותר. שינויים מגיעים ל-`main` רק דרך pull request שעובר את בדיקות ה-CI.

עצם הגשת התרומה מהווה הסכמה לכך שהקוד יופץ ברישיון Apache-2.0 והטקסט והנתונים ברישיון CC-BY-4.0, כמפורט ב־`NOTICE`.

## אבטחה

דווחו על פגיעויות באופן פרטי; ראו `SECURITY.md`.

ההשתתפות כפופה ל[קוד ההתנהגות](../../CODE_OF_CONDUCT.md).
