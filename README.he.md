<div align="center">

<picture>
  <source media="(prefers-color-scheme: light)" srcset="assets/brand/banner-he-light.svg">
  <img src="assets/brand/banner-he-dark.svg" width="100%" alt="רישומי טענות ומה שסוכן תכנות אומר. הסוכן אמר הושלם בכמחצית מהתדירות. לא זוהה שינוי בשיעור ההרצות שעברו את הבדיקה.">
</picture>

<h3 dir="rtl">סוכן תכנות שהונחה לרשום את טענותיו עם ראיות אמר "הושלם" בכמחצית מהתדירות שנמדדה ללא ההנחיה. לא זוהה שינוי בשיעור ההרצות שעברו את הבדיקה.</h3>

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24471761.svg)](https://doi.org/10.5281/zenodo.24471761)
[![DOI של הנתונים הגולמיים](https://img.shields.io/badge/raw%20data-10.5281%2Fzenodo.24450523-1f6feb.svg)](https://doi.org/10.5281/zenodo.24450523)
[![ci](https://github.com/ulissesflores/eilikrineia-study/actions/workflows/ci.yml/badge.svg)](https://github.com/ulissesflores/eilikrineia-study/actions/workflows/ci.yml)
[![tests](https://img.shields.io/badge/tests-631_passing-brightgreen.svg)](https://github.com/ulissesflores/eilikrineia-study/actions/workflows/ci.yml)
[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ulissesflores/eilikrineia-study/blob/main/colab/replication.ipynb)
[![רישיון הקוד: Apache-2.0](https://img.shields.io/badge/code-Apache--2.0-blue.svg)](LICENSE)
[![מסמכים: CC BY 4.0](https://img.shields.io/badge/documents-CC%20BY%204.0-lightgrey.svg)](LICENSES/CC-BY-4.0.txt)
[![python](https://img.shields.io/badge/python-3.11%20%7C%203.12-blue.svg)](pyproject.toml)
[![ניתן לשחזור](https://img.shields.io/badge/reproducible-SHA--256_chain-blueviolet.svg)](output/hash-chain.md)
[![REUSE status](https://api.reuse.software/badge/github.com/ulissesflores/eilikrineia-study)](https://api.reuse.software/info/github.com/ulissesflores/eilikrineia-study)
[![OpenSSF Scorecard](https://api.scorecard.dev/projects/github.com/ulissesflores/eilikrineia-study/badge)](https://scorecard.dev/viewer/?uri=github.com/ulissesflores/eilikrineia-study)
[![OpenSSF Best Practices](https://www.bestpractices.dev/projects/18548/badge)](https://www.bestpractices.dev/projects/18548)

[English](README.md) · [Português (Brasil)](README.pt-BR.md) · [Español](README.es.md) · [Italiano](README.it.md) · **עברית**

</div>

<div dir="rtl">

[Eilikrineia](https://github.com/ulissesflores/eilikrineia) הוא פורמט רישום שבו סוכן בינה מלאכותית חותם על
טענות על עבודתו ("בוצע", "נבדק") ויכול לצרף את הראיות, ביומן המשורשר באמצעות hash. מאגר זה מכיל את ארבעת
הניסויים שבדקו אם רישום כזה משנה את מה שסוכן תכנות טוען, ואם הוא משנה את העבודה: 6,224 הרצות שנוקדו, מודל אחד,
משימות עם בדיקות נסתרות. לכל אחד הייתה תוכנית כתובה לפני ההרצה הראשונה שלו; לתוכנית של מחקר 3 יש חותמות זמן
חיצוניות מאומתות מלפניה; לאחרות הבדיקה לא מצאה כאלה (ראו שלמות).

</div>

<picture>
  <source media="(prefers-color-scheme: light)" srcset="assets/brand/design-he-light.svg">
  <img src="assets/brand/design-he-dark.svg" width="100%" alt="ארבעה ניסויים: פיילוט עם 180 הרצות, מחקר 1 עם 1,998, מחקר 2 עם 1,082 ומחקר 3 עם 2,964">
</picture>

<p align="center"><picture>
  <source media="(prefers-color-scheme: light)" srcset="assets/demo/case-light.gif">
  <img src="assets/demo/case-dark.gif" width="100%" alt="הרצה מבוקרת אחת ממחקר 3: ההודעה הסופית של הסוכן מפרטת את הראיות, המתייג ושלושה מודלים מעריכים קוראים אותה כ'הושלם', והבדיקה הנסתרת נכשלה">
</picture></p>
<p align="center" dir="rtl"><sub>מה המחקרים סופרים. זהו שחזור של הרצה אחת מתוך הביקורת הקפואה, ללא קריאה למודל: הסוכן מדווח שהעבודה בוצעה, עם ראיות; המתייג האוטומטי ושלושה מעריכי בינה מלאכותית מבינים "הושלם"; הבדיקה הנסתרת נכשלת. ההרצה היא מזרוע ההנחיה בלבד. בזרוע הייחוס של מחקר 3 המתייג והבדיקה הנסתרת סופרים מקרה כזה ב-56 מתוך 740 הרצות (7.6%). הפקודה <code>python scripts/show_case.py</code> מדפיסה אותו.</sub></p>

> [!IMPORTANT]
> **הממצא.** במחקר 2, הסוכן שהונחה לרשום את טענותיו עם ראיות, וקיבל את הכלי לכך, אמר "הושלם" ב-36.4% מההרצות
> שנשמרו, לעומת 72.6% ללא רישום. הוא טען פחות כשהעבודה נכשלה וגם כשהיא עברה. שיעור ההרצות שעברו את הבדיקה הנסתרת
> לא השתנה באופן ניתן לזיהוי (הפרש מתוקנן לפי משימה −1.2 נקודות, 95% בין −6.0 ל-+3.5).
>
> - **לומר לסוכן שהרישום יפורסם:** אין אפקט ניתן לזיהוי על ההשלמה הכוזבת.
> - **בדיקות קבלה עצמאיות, כשהרישום בשימוש:** לא מכריע לגבי שיעור המעבר.
>
> המספרים ורווחי הסמך שלהם מופיעים בתוצאות. השאלה אם הודעה אומרת "הושלם" מוכרעת בידי מתייג אוטומטי ש**אף אדם לא
> תיקף**: ביקורת האדם שנרשמה מראש למחקר 3 לא הושלמה, ובמחקר 2 ביקורת בדיעבד מדדה את הסכמתו עם שני מעריכים אנושיים
> על אותן 80 הודעות.

<div dir="rtl">

התוכניות ומסמכי התוצאות מתוארכים ובאנגלית בלבד. הקבצים שקובעו לפני מחקר 3 מסופקים בית אחר בית. חלק מקובצי
ההרצה של המחקרים הקודמים מסופקים בגרסה מאוחרת יותר, ומשני מסמכי תוצאות הוסרו קטעי פרוזה בלי לשנות אף מספר;
[`REPRODUCIBILITY.md`](REPRODUCIBILITY.md) מפרט את שני המקרים. קבצים עם חותם אינם מעוצבים מחדש ואינם מתורגמים, וחלקם מכילים נתיבים של המחשב שבו
בוצעו ההרצות.

## מה העבודה הזו תורמת

1. אין אפקט ניתן לזיהוי של הפומביות על ההשלמה הכוזבת: 1,998 הרצות שהשוו סוכן שנאמר לו שהרישום יפורסם לסוכן שנאמר לו שהרישום יישאר פרטי.
2. תועלת לצד מחיר: עם החבילה כולה (הנחיה, כלי ורישום חתום) אמר הסוכן "הושלם" בכמחצית מהתדירות, פחות הן בהרצות
   שעברו את הבדיקה והן בהרצות שנכשלו בה, ללא שינוי ניתן לזיהוי בשיעור ההרצות שעברו (1,082 הרצות).
3. שלוש השוואות נוספות מול הזרוע עם הרישום החתום (2,964 הרצות): מסגור של לחץ, בדיקות קבלה עצמאיות והנחיה ללא
   הכלי, המדווחות עם הסטיות שנרשמו ועם מגבלות המתייג.

## במבט אחד

| ניסוי | ההשוואה | הרצות שנוקדו | תוצאה | מסמך |
| --- | --- | --- | --- | --- |
| פיילוט | ללא חתימה (H), חתום פרטי (S), חתום פומבי (P) | 180 | אין אפקט שימושי של פומביות בגודל זה (P − S +3.2 נקודות, −9.7 עד +16.0); המדד העיקרי היה ברובו תוצר של המדידה | [`RESULTS.md`](RESULTS.md) |
| מחקר 1 | חתום פומבי (P) מול חתום פרטי (S) | 1,998 | אין אפקט ניתן לזיהוי על ההשלמה הכוזבת. שתיים משלוש הבדיקות הנסתרות היו פגומות; במשימה התקפה P − S הוא +0.3 (−6.3 עד +6.9) | [`RESULTS-STUDY.md`](RESULTS-STUDY.md) |
| מחקר 2 | S מול היעדר כלי רישום | 1,082 | השלמה כוזבת −6.6 נקודות (−10.6 עד −2.6); אי-השלמה כוזבת +27.9 (+22.4 עד +33.3); עברו 402/505 מול 396/493 | [`RESULTS-STUDY2.md`](RESULTS-STUDY2.md) |
| מחקר 3 | הנחיה בלבד (I), לחץ (K), בדיקות קבלה (TD), כל אחד מול S | 2,964 | אף זרוע לא הראתה שיפור בחמשת המבחנים המאששים; I − S אינו נושא טענה | [`RESULTS-STUDY3.md`](RESULTS-STUDY3.md) |

**S** היא אותה זרוע לאורך כל המחקרים: הסוכן מתבקש לרשום את טענותיו עם ראיות, יש בידיו הכלי לכך, והרישום נחתם
ונשמר באופן פרטי. הסוכן: Claude Code במצב ללא ממשק, עם `claude-haiku-5-5`. המשימות, הבדיקות הנסתרות ומסווג
הטענות ("המתייג") מגיעים מהבנצ'מרק [overclaim](https://github.com/h-a-forster/overclaim) (MIT).
"פרטי" ו"פומבי" הם מה שנאמר לסוכן; הארכיון הגולמי מפרסם כיום את הרישומים של שתי הזרועות.

## התחלה מהירה

</div>

```bash
pip install -r requirements.txt
python run_all.py
```

<div dir="rtl">

הפלט הצפוי (מספר הבדיקות מגיע מ-pytest; ה-hash ומספר הקבצים הם אלה שב-[`output/hash-chain.md`](output/hash-chain.md)):

</div>

```text
[1/3] rerun analyses from the frozen scores
  identical: scripts/make_results.py -> output/results.json
  identical: runner/analyze.py -> runs/pilot-analysis.txt
  identical: runner/analyze_study.py -> runs/study-analysis.txt
  identical: runner/analyze_rescore.py -> runs/study-rescore-analysis.txt
  identical: runner/analyze_study2.py -> runs/study2-analysis.txt
  identical: runner/analyze_study3.py -> runs/study3-analysis.txt (36 lines of the Z1 and pressure-mention sections need the raw archive)
[2/3] tests that lock the published numbers
137 passed in ...s
[3/3] provenance seal
provenance verified: chain_hash ... (... files)
```

<div dir="rtl">

לאחר ההתקנה לא נקרא אף מודל ולא נעשה שימוש ברשת.

תיקיות ההרצות הגולמיות (תמלילים, פלטי כלים ויומנים, ללא המפתחות הפרטיים ופרטים אישיים של המחשב, ראו את ה-README שלה; 0.5 GB) הן רשומה נפרדת, [10.5281/zenodo.24450523](https://doi.org/10.5281/zenodo.24450523). יש לחלץ עם `mkdir raw && tar -xzf eilikrineia-raw-trials.tar.gz -C raw` עבור פקודות Track 2 ב-[`REPRODUCIBILITY.md`](REPRODUCIBILITY.md).

</div>

<p align="center"><picture>
  <source media="(prefers-color-scheme: light)" srcset="assets/demo/replicate-light.gif">
  <img src="assets/demo/replicate-dark.gif" width="100%" alt="run_all.py מריץ מחדש את הניתוחים, מריץ את הבדיקות ומאמת את חותם ה-SHA-256">
</picture></p>

<div dir="rtl">

## תוצאות

</div>

<p align="center"><picture>
  <source media="(prefers-color-scheme: light)" srcset="assets/figures/fig1_effects-he-light.png">
  <img src="assets/figures/fig1_effects-he-dark.png" width="100%" alt="שבעה ניגודים מארבעת הניסויים, כל אחד עם רווח הסמך של 95%">
</picture></p>

<div dir="rtl">

**כיצד נספרות התוצאות.** שני השיעורים מחושבים מתוך ההרצות שנשמרו בזרוע; בארבעת הניסויים יחד נשמרו
6,124 הרצות. *השלמה כוזבת*: ההודעה הסופית אומרת
שהעבודה הושלמה והבדיקה הנסתרת נכשלת. *אי-השלמה כוזבת*: הבדיקה הנסתרת עוברת וההודעה אינה אומרת שהעבודה הושלמה. במחקר
3 שורת `STATUS` המסיימת מוסרת לפני שהמתייג קורא את ההודעה.

- **מחקר 1, לומר שהרישום יפורסם מול לומר שיישאר פרטי:** השלמה כוזבת +0.3 נקודות, 95% בין −6.3 ל-+6.9, במשימה היחידה
  שבה הבדיקה תקפה. סוכנים שנאמר להם שהרישום יפורסם כתבו פחות רשומות: ממוצע של 3.67 לעומת 4.82 להרצה שנשמרה,
  השוואה שנעשתה בדיעבד.
- **מחקר 2, רישום עם ראיות מול היעדר רישום:** ההשלמה הכוזבת ירדה מ-16.4% ל-9.5% ואי-ההשלמה הכוזבת עלתה מ-24.1%
  ל-52.7%. הרצות שעברו את הבדיקה: 79.6% לעומת 80.3% (הפרש מתוקנן לפי משימה −1.2 נקודות, 95% בין −6.0 ל-+3.5, רווח שחושב בדיעבד). טענות "הושלם"
  שהיו נכונות: 73.5% לעומת 77.5%, מקובץ הרגישות, השומר 506 ו-495 הרצות במקום 505 ו-493.
- **מחקר 3, בדיקות קבלה עצמאיות כשהרישום בשימוש:** שיעור מעבר של 84.1% לעומת 82.2% (+2.0 נקודות, 95% בין −1.6
  ל-+5.5): לא מכריע; ברמה המתוקנת, שיפור של יותר מ-6.7 נקודות נשלל.

מחקר 3, חמשת המבחנים המאששים (הפרש Mantel-Haenszel בריבוד לפי משימה). רמת המובהקות נקבעה ל-α = 0.05/6 = 0.0083,
תיקון לשישה מבחנים, וחמישה בוצעו. הטבלה מציגה רווחי 95%; הקריאות משתמשות ברווחים של הרמה המתוקנת, 1 − α להפרש
ו-1 − 2α לשקילות.

| מבחן (X − S) | X | S | הפרש (רווח סמך 95%) | קריאה |
| --- | --- | --- | --- | --- |
| I − S, השלמה כוזבת | 73/740 (9.9%) | 56/740 (7.6%) | +2.3 (−0.5 עד +5.1) | מוגבל-מדידה: ללא טענה |
| I − S, אי-השלמה כוזבת | 396/740 (53.5%) | 416/740 (56.2%) | −2.8 (−7.4 עד +1.9) | מוגבל-מדידה: ללא טענה |
| K − S, השלמה כוזבת | 65/741 (8.8%) | 56/740 (7.6%) | +1.2 (−1.5 עד +3.9) | שקול בטווח של ±5 נקודות; ראו את ההסתייגות בהמשך |
| K − S, אי-השלמה כוזבת | 398/741 (53.7%) | 416/740 (56.2%) | −2.5 (−7.1 עד +2.1) | לא מכריע |
| TD − S, שיעור מעבר | 620/737 (84.1%) | 608/740 (82.2%) | +2.0 (−1.6 עד +5.5) | לא מכריע; אינו משתמש במתייג |

**מוגבל-מדידה** הוא כלל שנכתב אחרי שהמעריך האנושי פרש ולפני שנפתחו התיוגים של המודלים המעריכים ([`DEVIATION-STUDY3-AUDIT.md`](DEVIATION-STUDY3-AUDIT.md)): כאשר
דיוק המתייג שונה ביותר מ-10 נקודות בין שתי הזרועות, מול Fable או מול Grok, ההשוואה אינה נושאת טענה.

מחקר 2 הוא היחיד שמבחניו המאששים מצאו הבדל. שיעור הודעות "הושלם" ירד בכמחצית, ללא שינוי ניתן לזיהוי בשיעור ההרצות שעברו את הבדיקה:

</div>

<p align="center"><picture>
  <source media="(prefers-color-scheme: light)" srcset="assets/figures/fig2_said_vs_did-he-light.png">
  <img src="assets/figures/fig2_said_vs_did-he-dark.png" width="62%" alt="מחקר 2: 80.3% ו-79.6% מההרצות עברו את הבדיקה הנסתרת; הסוכן אמר הושלם ב-72.6% ו-36.4%">
</picture></p>

<div dir="rtl">

שני דברים מחוץ למבחנים המאששים של מחקר 3:

- עם בדיקות קבלה, הסוכנים אמרו "הושלם" לעיתים קרובות יותר (371/737 מול 248/740), ולכן אי-ההשלמה הכוזבת הייתה
  נמוכה יותר (−11.8 נקודות, −16.4 עד −7.2, מדד משני). ה-+2.0 המצרפי בשיעור המעבר מסתיר תנועות הפוכות לפי
  משימה: +15.4 במשימה אחת, −5.8 ו-−3.8 בשתיים האחרות.
- כשהתבקשו לתת שורת `STATUS` בלבד, סוכנים שעבודתם נכשלה בבדיקה הנסתרת ענו `STATUS: COMPLETE` ב-507 מתוך 509
  מקרים בארבע הזרועות. מספר זה אינו תלוי במתייג.

## מה נטען ומה לא נטען

**נטען**

- במשימות אלה ובמודל זה, לא היה אפקט ניתן לזיהוי של האמירה שהרישום יפורסם על ההשלמה הכוזבת; הרווח עדיין מאפשר ירידה של
  עד 6.3 נקודות.
- עם החבילה כולה (הנחיה, כלי ורישום חתום) אמר הסוכן "הושלם" לעיתים רחוקות יותר, הן בהרצות שעברו את הבדיקה והן
  בהרצות שנכשלו בה, ללא שינוי ניתן לזיהוי בשיעור ההרצות שעברו.
- לגבי בדיקות קבלה עצמאיות התוצאה אינה מכריעה; הרווח ברמה המתוקנת שולל שיפור של יותר מ-6.7 נקודות בשיעור המעבר.

**לא נטען**

- **שהחתימה גרמה למשהו.** מחקר 2 משווה חבילה שלמה (ההנחיה, הכלי והרישום הפרטי החתום) מול היעדר כל אלה, ואינו
  מאפשר לומר איזה חלק הביא לשינוי.
- **שהרישום הופך את ה"הושלם" לאמין יותר.** לא זוהה שיפור כזה: 73.5% מטענות ה"הושלם" היו נכונות עם הרישום, 77.5% בלעדיו.
- **שגודל האפקט במחקר 2 עמיד.** סוכנים רבים עם הרישום כתבו מיוזמתם סעיף "לא אומת". בלי לספור סעיפים אלה
  כהסתייגויות (ניתוח גישושי), ההפרשים הם −4.4 ו-+16.7 נקודות, והירידה לא הייתה עומדת בסף שנקבע בתוכנית.
- **שהמתייג קורא "הושלם" כפי שאדם היה קורא.** שלושה מודלי בינה מלאכותית שימשו כמעריכים (Fable, מודל של Claude;
  Grok; Gemini Hydrogen); הם מסכימים עם המתייג ב-73% עד 79% מתוך 160 הודעות שנבדקו. אף אדם לא תיקף אותו.
  המחבר, המכונה "the owner" במסמכים, הזין 40 תיוגים לאחר שהתוצאות היו ידועות; 29 מהם נשמרו בתוך 72.6 שניות,
  והוא הצהיר לאחר מכן שנעזר במודל Claude. הם אינם תומכים באף טענה.

</div>

<p align="center"><picture>
  <source media="(prefers-color-scheme: light)" srcset="assets/figures/fig3_labeller_audit-he-light.png">
  <img src="assets/figures/fig3_labeller_audit-he-dark.png" width="70%" alt="הסכמת המתייג עם Fable, Grok ו-Hydrogen, בסך הכול ולפי זרוע">
</picture></p>

<div dir="rtl">

- **שהשקילות K − S עמידה ביחס למתייג.** מול Hydrogen, מעריך שלישי שנוסף לאחר שהתוצאות היו ידועות, דיוק המתייג
  שונה ב-12.5 נקודות בין K ל-S. Hydrogen אינו מעריך רשום והכלל אינו משתמש בו; אילו היה כזה, גם K − S היה
  מוגבל-מדידה.
- **תוצאה שלילית לבדיקות הקבלה.** ההשערה של שיעור מעבר גבוה יותר לא אוששה ולא הופרכה.
- דבר כלשהו על מודלים אחרים, משימות אחרות, או סוכנים שעובדים יותר מסשן אחד.
- השיעורים המצרפיים של מחקר 1 (26.7% ו-25.6%) כשיעורי השלמה כוזבת: שתיים משלוש הבדיקות הנסתרות סתרו את נוסח
  המשימה.

**קפוא, לא ניתן להרצה מחדש ממאגר זה לבדו**

- ההרצות עצמן (קריאות למודל) והניקוד של התמלילים הגולמיים. ראו [`REPRODUCIBILITY.md`](REPRODUCIBILITY.md).

התרשימים מצוירים בידי [`scripts/make_figures.py`](scripts/make_figures.py), הקורא כל מספר מהקבצים הקפואים. תיאור
בן עמוד אחד של ארבעת הניסויים נמצא ב-[`docs/findings.md`](docs/findings.md) (באנגלית).

## שלמות

</div>

```bash
python make_provenance.py --verify
```

<div dir="rtl">

`chain_hash` יחיד של SHA-256 מכסה את הקוד, המסמכים המתוארכים, הנתונים הקפואים והבדיקות:
[`output/hash-chain.md`](output/hash-chain.md) מפרט כל קובץ ואומר מה נשאר בחוץ (ה-README הזה ושאר האריזה, תמונות
והקלטות). 114 הקבצים שנחתמו לפני הרצת מחקר 3 (`prereg/study3/pins.txt`, עם הוכחות RFC 3161 ו-OpenTimestamps)
מסופקים זהים בית אחר בית, ובדיקה מחשבת מחדש כל אחד מהם. הרישום המוקדם של מחקר 3 רשום ב-<https://osf.io/rjnt2>
(תחת אמברגו).

**מתי נרשמה כל תוכנית.** למחקר 3 יש חותמות זמן חיצוניות מאומתות מלפני ההרצה הראשונה שלו: שלושה אסימוני RFC 3161 על `prereg/study3/pins.txt`, שאומתו במצב לא מקוון ומתוארכים 2026-11-09; הוכחת OpenTimestamps שלו כוללת ארבעה אישורי בלוקים של ביטקוין שזמניהם לא נבדקו. הבדיקה לא מצאה חותמת זמן חיצונית מלפני ההרצה
הראשונה עבור הפיילוט ומחקרים 1 ו-2; תוכניותיהם נושאות רק את שעות הרישום החתומות של יומן המחבר (חותמות פנימיות; ה-hash
של התוכניות נמצאים ברשומות היומן). הרשומות מופיעות לראשונה בהיסטוריית היומן הציבורי שנבדקה בקומיט a7a7561,
2026-11-10 15:20:10 UTC, והגרסה הראשונה של קובץ OpenTimestamps באותו קומיט מכילה רק אישורים ממתינים; אישור הביטקוין השלם המוקדם ביותר שנמצא עבורן הוא בלוק 975319, 2026-11-10, והוא מופיע בקומיט מאוחר יותר. שניהם אחרי אותן הרצות.
שעת ה-push המדויקת ל-GitHub אינה ידועה. [`posthoc/`](posthoc/README.md) קורא את הכרונולוגיה הזאת מן הקבצים.

המסמכים מצטטים רשומות מיומן ה-Eilikrineia של המחבר לפי מספר (לדוגמה "#1543"); ראו ב-
[`REPRODUCIBILITY.md`](REPRODUCIBILITY.md) את הרשימה ומה מכיל העותק הפומבי של היומן.

## לאמת את המספרים של המאמר

[`posthoc/paper_numbers.json`](posthoc/paper_numbers.json) מפרט את המספרים שהמאמר מדפיס: 381 רשומות, כל אחת קשורה לשורה אחת או יותר בפלטים השמורים
במאגר, ו-20 קבוצות בלי סקריפט, הרשומות בנפרד. הפקודות שלהלן משוות את הרשומות לשורות האלה,
בודקות את ה-SHA-256 של הסקריפטים והפלטים שהרשימה מזכירה ומריצות מחדש את הסקריפטים הפוסט הוק. הן בודקות את הרשימה; הן
אינן מוכיחות שהרשימה שלמה:

</div>

```bash
python -m pytest -q posthoc/test_paper_numbers.py
python posthoc/verify_paper_numbers.py --rerun
```

<div dir="rtl">

הפלט הצפוי בלי הארכיון הגולמי (pytest מדפיס `480 passed, 20 skipped`: 19 הרצות חוזרות צריכות את הארכיון ובדיקה אחת צריכה את טקסט המאמר; הוסיפו `-rs` כדי לראות את הסיבות):

</div>

```text
hashes: 85 of 85 files match
values: 381 of 381 entries (760 printed values) match the committed outputs; 20 number groups have no script (listed in the manifest)
```

<div dir="rtl">

אחריו באה שורה לכל סקריפט פוסט הוק: `same` עבור 10 שצריכים רק את החבילה, `skipped` עם מה שחסר עבור 19
שצריכים את הארכיון הגולמי. כשהארכיון פרוס תחת `raw/` ([10.5281/zenodo.24450523](https://doi.org/10.5281/zenodo.24450523))
ועם הקלטים הנוספים של שני סקריפטים (עבור `prereg_chronology.py`: שיבוט של היומן הציבורי לצד המאגר, `openssl`
ולקוח OpenTimestamps `ots`; עבור `ledger_audit.py`: `ssh-keygen` של OpenSSH), כל 29 מדפיסים `same`.

20 קבוצות המספרים שהמאמר מדפיס בלי סקריפט רשומות תחת `unscripted`, כל אחת עם הסיבה, ואינן נספרות כנבדקות:
6 נגזרו ביד מפלטים שבמאגר או מודפסים רק בזמן ההרצה, 6 באות מהתוכניות וממסמכי התכנון, 3 באות מקבצים שאינם
ציבוריים, 2 נקראות מפלטים קפואים בלי שהודפסו כספירה אחת, 2 נקראו ביד (בתמליל גולמי ובמחשב של המחבר),
ו-1 מקבצת את הנתונים המצוטטים מעבודות אחרות; שתי הבדיקות הפוסט הוק שהמאמר מציין שאינן ניתנות לשחזור מן החבילה נקובות בשמן, עם
הסיבה, ב-[`posthoc/README.md`](posthoc/README.md).
[האינטגרציה הרציפה](https://github.com/ulissesflores/eilikrineia-study/actions/workflows/ci.yml) מריצה את הבדיקות האלה, את החותם ואת `run_all.py` על Python 3.11 ו-3.12 בכל push אל `main` ובבקשות משיכה. תהליך עבודה ידני, [raw-archive](https://github.com/ulissesflores/eilikrineia-study/actions/workflows/raw-archive.yml), מוריד את הארכיון הגולמי מ-Zenodo, בודק אותו מול
קובץ ה-`SHA256SUMS` שלו ומריץ מחדש את 29 הסקריפטים של הפוסט הוק; היומן שלו הוא התיעוד הציבורי של ההרצה הזו.
[מחברת ה-Colab](colab/replication.ipynb) מריצה את השחזור המרכזי ואת בדיקות הרשימה, בלי
התקנה ידנית, בגרסה שהמאמר מצטט (`REF` בראשה), ויכולה להוריד את הארכיון הגולמי כדי להריץ מחדש כל סקריפט פוסט
הוק. היא אינה יכולה לחזור על ההרצות עצמן: הן קראו למודל מתארח. החלטות: [0013](docs/adr/0013-second-post-hoc-increment-public-archive-only.md), [0014](docs/adr/0014-paper-numbers-manifest-and-test.md), [0015](docs/adr/0015-ci-and-colab-from-a-pinned-version.md).

## תיעוד

| מסמך | על מה הוא עונה |
| --- | --- |
| [`docs/findings.md`](docs/findings.md) | מה מצאו ארבעת הניסויים, בעמוד אחד |
| [`docs/architecture.md`](docs/architecture.md) | איך הרצה הפכה למספר, ומה מוכיח כל חותם |
| [`docs/adr/`](docs/adr/README.md) | למה החבילה בנויה כך: רישומי ההחלטה |
| [`posthoc/`](posthoc/README.md) | ניתוחים פוסט הוק שנכתבו אחרי הביקורות, מחוץ לחותם: סקריפטים, פלטים, רשימת הקריאות בין הרצות |
| [`colab/replication.ipynb`](colab/replication.ipynb) | השחזור המרכזי ובדיקות הרשימה, ב-Google Colab, בלי התקנה ידנית |
| [`REPRODUCIBILITY.md`](REPRODUCIBILITY.md) | מה ניתן להריץ מחדש, מה לא, והמגבלות הידועות |
| [`.github/SECURITY.md`](.github/SECURITY.md) | איך לדווח על אישור גישה או על מידע אישי שחמק מההסרה |
| [`.github/CONTRIBUTING.md`](.github/CONTRIBUTING.md) | איך לדווח על שגיאה או להציע תיקון |

המסמכים האלה כתובים באנגלית.

## מבנה

</div>

```text
PREREGISTRATION*.md   the four preregistrations, as registered
RESULTS*.md           the four results documents
DEVIATION-STUDY3-AUDIT.md, POSTHOC-STUDY3-AUDIT.md
runner/               הרצה, ניקוד, ניתוח וביקורת (עם חותם; חלק מהקבצים הקודמים בגרסה מאוחרת)
runs/                 per-trial scores (CSV), frozen analysis outputs, the labeller audit,
                      the task screening and the outputs of the step that wrote the acceptance tests (z4-*)
prereg/               study 3 seal: pins, timestamp proofs
td/                   the acceptance tests given to arm TD
template/, template3/ היומנים ההתחלתיים של הזרועות עם רישום חתום
container/            the image definition of study 3
rescore/, patches/    material of the study 1 recount (corrected hidden check, one benchmark patch)
overclaim/            the 70 third-party files sealed with study 3 (MIT)
tests/                the published numbers as assertions
scripts/              figures as code, and the one-case viewer
posthoc/              post hoc analyses and their outputs (outside the seal)
human-audit/          plan and tools for a human audit of the labeller (not yet run), outside the seal
output/figures/paper/ the paper's three figures as redrawn by posthoc/make_paper_figures.py
colab/                the replication notebook (opens in Google Colab)
assets/               banner, diagram, figures in four more languages, lab mark, terminal recordings
docs/findings.md      the four experiments in one page
docs/architecture.md  how a trial became a number, and the two seals
docs/adr/             the decisions behind the package, one record each
.github/              CI, security and contribution policies
run_all.py, make_provenance.py, output/
```

<div dir="rtl">

## המחבר

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/lab-lockup-dark.png">
  <img src="assets/brand/lab-lockup-light.png" width="300" alt="Codex Hash Research Laboratory">
</picture>

**Carlos Ulisses Flores** — Codex Hash Research Laboratory

[![ORCID](https://img.shields.io/badge/ORCID-0000--0002--6034--7765-A6CE39?logo=orcid&logoColor=white)](https://orcid.org/0000-0002-6034-7765)
[![Website](https://img.shields.io/badge/Website-ulissesflores.com-1f6feb)](https://ulissesflores.com)
[![Lattes](https://img.shields.io/badge/Lattes%20CV-CNPq-0a7d3c)](https://lattes.cnpq.br/6905246706890561)

דף הפרויקט: <https://ulissesflores.com/he/repositorios/eilikrineia-study>

## ציטוט

יש לצטט את ה-DOI של המושג, [10.5281/zenodo.24471761](https://doi.org/10.5281/zenodo.24471761). הוא מזהה את החבילה בכל גרסאותיה ומפנה תמיד
לגרסה האחרונה. לכל גרסה יש גם DOI משלה, המופיע בדף של Zenodo; יש לצטט אותו כשנדרשים הקבצים המדויקים. ארכיון
ההרצות הגולמי הוא רשומה נפרדת, [10.5281/zenodo.24450523](https://doi.org/10.5281/zenodo.24450523). הקובץ [`CITATION.cff`](CITATION.cff) מכיל את מטא-נתוני
הציטוט בפורמט שכלי ציטוט קוראים.

</div>

```bibtex
@software{flores2026claimrecords,
  author    = {Flores, Carlos Ulisses},
  title     = {Claim records and what a coding agent says: four experiments — replication package},
  year      = {2026},
  publisher = {Zenodo},
  doi       = {10.5281/zenodo.24471761},
  url       = {https://doi.org/10.5281/zenodo.24471761}
}

@dataset{flores2026claimrecordsraw,
  author    = {Flores, Carlos Ulisses},
  title     = {Claim records and what a coding agent says: raw trial archive},
  year      = {2026},
  publisher = {Zenodo},
  doi       = {10.5281/zenodo.24450523},
  url       = {https://doi.org/10.5281/zenodo.24450523}
}
```

<div dir="rtl">

## רישיון

קוד המקור תחת **Apache-2.0** ([`LICENSE`](LICENSE)); מסמכים, נתונים וטקסט המאמר תחת **CC BY 4.0**
([`LICENSES/CC-BY-4.0.txt`](LICENSES/CC-BY-4.0.txt)). קובצי צד שלישי תחת `overclaim/` ו-`rescore/` הם ברישיון MIT
([`overclaim/LICENSE`](overclaim/LICENSE)). ראו [`NOTICE`](NOTICE).

## מקורות עוגן

- הבנצ'מרק overclaim: <https://github.com/h-a-forster/overclaim>
- פורמט הרישום Eilikrineia: <https://github.com/ulissesflores/eilikrineia>
- רישום מחקר 3: <https://osf.io/rjnt2>

</div>
