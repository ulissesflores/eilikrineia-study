<!--
SPDX-License-Identifier: CC-BY-4.0
SPDX-FileCopyrightText: 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
-->

# תרומה למאגר

[English](../../.github/CONTRIBUTING.md) · [Português (Brasil)](CONTRIBUTING.pt-BR.md) · [Español](CONTRIBUTING.es.md) · [Italiano](CONTRIBUTING.it.md) · **עברית**

החבילה הזו היא התיעוד של ארבעה ניסויים שכבר הורצו. היא אינה מפותחת עוד במובן הרגיל, אך אפשר לתקן אותה, לבדוק אותה ולהרחיב אותה.

## דיווח על שגיאה

פתחו issue עם הקובץ והשורה, מה כתוב שם, מה צריך להיות כתוב וכיצד אתם יודעים זאת (הכי טוב פקודה והפלט שלה). שגיאות במספר נבדקות תחילה מול הפלטים הקפואים שב-`runs/`.

התיקונים נעשים לפי הכללים שהמסמכים כבר פועלים לפיהם:

- קובץ חתום (כל קובץ הרשום ב-[`output/hash-chain.md`](../../output/hash-chain.md)) אינו נערך במקומו. תיקון לתוכנית או לתוצאה נכנס לקובץ חדש בעל תאריך בשורש, ששמו `DEVIATION*.md` או `POSTHOC*.md` (שתי התבניות כלולות בחותם). לאחר מכן הריצו `python make_provenance.py` כדי לכתוב את החותם החדש ו-`python run_all.py` כדי לבדוק אותו.
- חומר הקריאה (קובצי `README`, ‏`REPRODUCIBILITY.md`, ‏`docs/`) ניתן לתיקון ישירות. שינוי שנוגע במספר חייב לשמור על `README` האנגלי ועל ארבעת התרגומים זהים ברצפי הספרות, אחרת בדיקת התרגום נכשלת; המשפט שסביב המספר דורש קריאה, שהבדיקה אינה יכולה לבצע.

## שחזור

שחזור שמריץ ניסויים חדשים הוא מחקר חדש, ולא תיקון של המחקר הזה. אם אתם מריצים שחזור כזה, צטטו את החבילה הזו ואת רשומת הנתונים הגולמיים, וציינו מה שיניתם (מודל, גרסת הלקוח, משימות, סביבה). issue עם קישור אליו יתקבל בברכה.

## בקשות משיכה (Pull requests)

- הריצו `python run_all.py` לפני פתיחת אחד; הוא חייב להסתיים ב-`provenance verified`.
- ה-lint מכסה את הקוד שנכתב עבור החבילה, כולל `posthoc/`: ‏`ruff format --check . && ruff check . && interrogate -c pyproject.toml .`
- הקוד שב-`runner/`, ‏`td/`, ‏`template*/`, ‏`overclaim/`, ‏`rescore/` ו-`patches/` נשמר כפי שנקבע במקור ואינו מעוצב מחדש (ראו [ADR 0003](../adr/0003-sealed-files-shipped-byte-for-byte.md)).
- תרומות מתקבלות תחת הרישיון של החלק שהן נוגעות בו (ראו [`NOTICE`](../../NOTICE)).

בעיות פרטיות או אישורי גישה מטופלות דרך [`SECURITY.md`](../../.github/SECURITY.md), ולא דרך issue פומבי.

ההשתתפות כפופה ל[קוד ההתנהגות](../../CODE_OF_CONDUCT.md).
