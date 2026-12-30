# Awesome Legaltech [![Awesome](https://awesome.re/badge.svg)](https://awesome.re) [![GitHub Stars](https://img.shields.io/github/stars/chen-friedman/awesome-legaltech?style=social)](https://github.com/chen-friedman/awesome-legaltech) [![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](http://makeapullrequest.com)

<div align="center">

### **כלי טכנולוגיה משפטית ובינה מלאכותית בקוד פתוח**

*כלים פתוחים, מאגרי נתונים וקהילות לאנשי מקצוע במשפט ולמפתחים*

[![Legal Tech](https://img.shields.io/badge/Legal%20Tech-Open%20Source-blue?style=for-the-badge&logo=scale&logoColor=white)](https://github.com/topics/legal-tech)
[![AI Powered](https://img.shields.io/badge/AI%20Powered-Legal%20Solutions-purple?style=for-the-badge&logo=brain&logoColor=white)](https://github.com/topics/legal-ai)
[![Global Scope](https://img.shields.io/badge/Global-Jurisdiction%20Tagged-green?style=for-the-badge&logo=world&logoColor=white)](https://github.com/topics/global)

**[🇬🇧 English](README.md) | [🇮🇱 עברית](README_HE.md)**

</div>

---

## מה יש ברשימה

- **משפט תחילה:** כלים, נתונים ומודלים שנוצרו לעבודה משפטית, ולצידם פרק קצר אחד של אבני בניין כלליות
- **רישיונות פתוחים:** הרישיון של כל כלי מופיע לצידו, כדי שתוכלו לבדוק אותו לפני השימוש
- **היקף עולמי:** הרשומות מתויגות לפי תחום שיפוט
- **סטטוס גלוי:** בכלים ותיקים ששווה לשמור מופיעה שנת ה-commit האחרון

הכללה ברשימה אינה המלצה. פרויקטים רבים עדיין צעירים, ולכן כדאי לבדוק אותם לפני שימוש בתיקים אמיתיים.

---

## תוכן עניינים

<div dir="rtl">

| **נושא** | **רשומות** |
|---|---|
| [ניתוח חוזים ומסמכים](#ניתוח-חוזים-ומסמכים) | 7 |
| [מחקר משפטי ונתוני פסיקה/APIs](#מחקר-משפטי-ונתוני-פסיקהapis) | 9 |
| [שרתי MCP וסוכנים משפטיים](#שרתי-mcp-וסוכנים-משפטיים) | 5 |
| [כישורי סוכן AI לעבודה משפטית](#כישורי-סוכן-ai-לעבודה-משפטית) | 16 |
| [הרכבת מסמכים וכללים כקוד](#הרכבת-מסמכים-וכללים-כקוד) | 11 |
| [חתימה דיגיטלית](#חתימה-דיגיטלית) | 4 |
| [גילוי אלקטרוני ותביעות](#גילוי-אלקטרוני-ותביעות) | 4 |
| [ספריות NLP ומודלים משפטיים](#ספריות-nlp-ומודלים-משפטיים) | 6 |
| [מאגרי נתונים ומדדים](#מאגרי-נתונים-ומדדים) | 12 |
| [אבני בניין כלליות](#אבני-בניין-כלליות) | 25 |
| [למידה, קהילות ואוספים](#למידה-קהילות-ואוספים) | 7 |

</div>

---

## מדריך מהיר

- **אנשי מקצוע במשפט:** התחילו ב[ניתוח חוזים ומסמכים](#ניתוח-חוזים-ומסמכים), ואז עברו ל[מחקר משפטי ונתוני פסיקה/APIs](#מחקר-משפטי-ונתוני-פסיקהapis)
- **מפתחים:** התחילו ב[שרתי MCP וסוכנים משפטיים](#שרתי-mcp-וסוכנים-משפטיים), ב[מאגרי נתונים ומדדים](#מאגרי-נתונים-ומדדים) וב[אבני בניין כלליות](#אבני-בניין-כלליות)
- **ארגונים:** בדקו את [OpenContracts](https://github.com/Open-Source-Legal/OpenContracts) לניתוח מסמכים ואת [docassemble](https://github.com/jhpyle/docassemble) לטפסים מודרכים

---

## ניתוח חוזים ומסמכים

*בדיקה, חילוץ מידע וסימון שינויים במסמכים משפטיים*

<div dir="rtl">

| **פרויקט** | **מה הוא עושה** | **תחום שיפוט** | **רישיון** |
|---|---|---|---|
| **[Adeu](https://github.com/dealfluence/adeu)** | מאפשר לסוכני AI לערוך קובצי DOCX כשינויים במעקב של Word (שרת MCP וערכות פיתוח) | עולמי | MIT |
| **[AI WorkDeck](https://github.com/AI-WorkDeck/aiworkdeck)** | סביבת עבודה שולחנית לפי תיקים, שבה עריכות AI מוצגות כשינויים במעקב ב-Word לאישור המשתמש | עולמי | AGPL-3.0 |
| **[ContextGem](https://github.com/shcherbak-ai/contextgem)** | ספרייה לחילוץ מידע מובנה מחוזים וממסמכים אחרים, עם הפניות למקור | עולמי | Apache-2.0 |
| **[Docxodus](https://github.com/JSv4/Docxodus)** | מנוע להצגה, לעריכה, להשוואה ולסימון שינויים בקובצי DOCX מתוך .NET, הדפדפן, Python או MCP | עולמי | MIT |
| **[LawGlance](https://github.com/lawglance/lawglance)** | עוזר משפטי מבוסס RAG | עולמי | Apache-2.0 |
| **[Mike](https://github.com/open-legal-products/mike)** | סביבת עבודה משפטית מבוססת AI לאירוח עצמי: בדיקת מסמכים, ניסוח, מחקר פסיקה אמריקאית ותוסף ל-Word | עולמי | MIT |
| **[OpenContracts](https://github.com/Open-Source-Legal/OpenContracts)** | פלטפורמה לתיוג, לניתוח ולתשאול של אוספי מסמכים משפטיים | עולמי | MIT |

</div>

---

## מחקר משפטי ונתוני פסיקה/APIs

*חקיקה, פסיקה והכלים לעבודה איתן*

<div dir="rtl">

| **פרויקט** | **מה הוא עושה** | **תחום שיפוט** | **רישיון** |
|---|---|---|---|
| **[Caselaw Access Project](https://lil.law.harvard.edu/our-work/caselaw-access-project/)** 🇺🇸 | יותר מ-6.7 מיליון החלטות של בתי משפט בארצות הברית | ארצות הברית | נתונים ציבוריים |
| **[CourtListener](https://github.com/freelawproject/courtlistener)** 🇺🇸 | ארכיון חיפוש של פסקי דין, תיקים וטיעונים בעל פה, כולל API | ארצות הברית | AGPL-3.0 |
| **[EUR-Lex SPARQL](https://eur-lex.europa.eu/content/help/data-reuse/sparql-endpoint.html)** 🇪🇺 | גישת SPARQL רשמית לחקיקה ולפסיקה של האיחוד האירופי | האיחוד האירופי | נתונים ציבוריים |
| **[Eyecite](https://github.com/freelawproject/eyecite)** 🇺🇸 | חילוץ מהיר של אזכורים משפטיים | ארצות הברית | BSD-2-Clause |
| **[Global Law](https://github.com/lexifina/global-law)** 🌍 | חקיקה ופסיקה מתחומי שיפוט רבים כהיסטוריית Git מתוארכת | עולמי | CC0-1.0 (הכלים); נוסחי החוק משתנים |
| **[Juriscraper](https://github.com/freelawproject/juriscraper)** 🇺🇸 | כלי גריפה לפסקי דין, לטיעונים בעל פה ולתוכן PACER | ארצות הברית | BSD-2-Clause |
| **[Knesset Data Pipelines](https://github.com/hasadna/knesset-data-pipelines)** 🇮🇱 | נתונים פתוחים על פעילות הכנסת; הפרויקט הממשיך של Open Knesset שהועבר לארכיון | ישראל | MIT |
| **[Open Legal Data](https://github.com/openlegaldata/oldp)** 🇩🇪 | פלטפורמה ו-API לנתונים משפטיים גרמניים | גרמניה | MIT |
| **[UK National Archives](https://nationalarchives.github.io/ds-find-caselaw-docs/public)** 🇬🇧 | API ציבורי לפסקי דין בריטיים | בריטניה | נתונים ציבוריים |

</div>

---

## שרתי MCP וסוכנים משפטיים

*חיבור עוזרי AI למקורות ולתהליכי עבודה משפטיים*

<div dir="rtl">

| **פרויקט** | **מה הוא עושה** | **תחום שיפוט** | **רישיון** |
|---|---|---|---|
| **[contract-ops-mcp](https://github.com/DrBaher/contract-ops-mcp)** | חושף לסוכני AI תשעה כלי חוזים מקומיים: חילוץ, ניסוח, בדיקה, השוואה ועוד | עולמי | MIT |
| **[intake-triage-mcp](https://github.com/granolacowboy/intake-triage-mcp)** | מיון פניות משפטיות דטרמיניסטי: איתור תחום עיסוק, חסם לבדיקת ניגוד עניינים וסביבת הערכה | עולמי | Apache-2.0 |
| **[Korean Law MCP](https://github.com/chrisryugj/korean-law-mcp)** 🇰🇷 | חקיקה, פסיקה ותקנות של קוריאה, כולל אימות אזכורים מול המקור הרשמי | דרום קוריאה | MIT |
| **[OpenCaseLaw](https://github.com/jonashertner/opencaselaw)** 🇨🇭 | פסיקה וחקיקה שווייצרית עם גרף אזכורים, דרך MCP, REST והורדה מרוכזת | שווייץ | MIT; הנתונים CC0 |
| **[Pasal.id](https://github.com/ilhamfp/pasal)** 🇮🇩 | חוקים ותקנות של אינדונזיה עם חיפוש, דרך אתר, REST API ושרת MCP | אינדונזיה | AGPL-3.0 |

</div>

---

## כישורי סוכן AI לעבודה משפטית

*מערכי הוראות שסוכני AI טוענים כדי לבצע משימות משפטיות*

> מידע נוסף על Agent Skills: [lawcal.ai/resources/skills](https://lawcal.ai/resources/skills).

### חבילות כישורים

<div dir="rtl">

| **כישור** | **מה הוא עושה** | **תחום שיפוט** | **רישיון** |
|---|---|---|---|
| **[Claude for Legal](https://github.com/anthropics/claude-for-legal)** | תוספים, סוכנים ומחברים לפי תחום עיסוק: מסחרי, פרטיות, עבודה, ליטיגציה, קניין רוחני ועוד | עולמי | Apache-2.0 |

</div>

### כישורים משפטיים ספציפיים

*מתוך [anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins) — ברישיון Apache-2.0*

<div dir="rtl">

| **כישור** | **מה הוא עושה** |
|---|---|
| **[brief](https://github.com/anthropics/knowledge-work-plugins/tree/main/legal/skills/brief)** | תדריך משפטי יומי חוצה אימייל, יומן וחוזים |
| **[compliance-check](https://github.com/anthropics/knowledge-work-plugins/tree/main/legal/skills/compliance-check)** | מזהה רגולציות רלוונטיות ואישורים נדרשים |
| **[compliance-tracking](https://github.com/anthropics/knowledge-work-plugins/tree/main/operations/skills/compliance-tracking)** | בדיקת GDPR/CCPA/DPA, בקשות נושאי מידע, ניטור רגולטורי |
| **[legal-response](https://github.com/anthropics/knowledge-work-plugins/tree/main/legal/skills/legal-response)** | תגובות תבניתיות להקפאות ליטיגציה, צווים, בקשות מידע |
| **[legal-risk-assessment](https://github.com/anthropics/knowledge-work-plugins/tree/main/legal/skills/legal-risk-assessment)** | מטריצת סיכונים חומרה × סבירות עם קריטריוני הסלמה |
| **[meeting-briefing](https://github.com/anthropics/knowledge-work-plugins/tree/main/legal/skills/meeting-briefing)** | תדריך מובנה טרום-פגישה למשא ומתן/בדיקות ציות |
| **[review-contract](https://github.com/anthropics/knowledge-work-plugins/tree/main/legal/skills/review-contract)** | בדיקת חוזה מול playbook משא ומתן; מייצר שינויי נוסח |
| **[signature-request](https://github.com/anthropics/knowledge-work-plugins/tree/main/legal/skills/signature-request)** | רשימת בדיקה טרום-חתימה + ניתוב חתימה אלקטרונית |
| **[triage-nda](https://github.com/anthropics/knowledge-work-plugins/tree/main/legal/skills/triage-nda)** | מיון NDA מהיר → ניתוב ירוק / צהוב / אדום |
| **[vendor-check](https://github.com/anthropics/knowledge-work-plugins/tree/main/legal/skills/vendor-check)** | תצוגה מאוחדת של הסכמי ספקים + מעקב דדליינים |

</div>

### כישורים לפי תחום שיפוט

<div dir="rtl">

| **כישור** | **מה הוא עושה** | **תחום שיפוט** | **רישיון** |
|---|---|---|---|
| **[direito-familiar-imobiliario](https://github.com/maiconfuhr/direito-familiar-imobiliario)** 🇧🇷 | מדריך להדיוטות בהסדרת נכסים, גירושין וירושה בברזיל (בפורטוגזית; הדין נכון למאי 2026) | ברזיל | MIT |

</div>

### כישורי עיבוד מסמכים

*מתוך [anthropics/skills](https://github.com/anthropics/skills)*

<div dir="rtl">

| **כישור** | **מה הוא עושה** |
|---|---|
| **[docx](https://github.com/anthropics/skills/tree/main/skills/docx)** | יצירה, קריאה, עריכת מסמכי Word עם עיצוב ותבניות |
| **[pdf](https://github.com/anthropics/skills/tree/main/skills/pdf)** | חילוץ טקסט/טבלאות, יצירה, מיזוג/פיצול ומילוי טפסי PDF |
| **[pptx](https://github.com/anthropics/skills/tree/main/skills/pptx)** | יצירה ועריכה של מצגות PowerPoint באופן תכנותי |
| **[xlsx](https://github.com/anthropics/skills/tree/main/skills/xlsx)** | יצירה, עריכה וניתוח גיליונות אלקטרוניים עם נוסחאות ותרשימים |

</div>

---

## הרכבת מסמכים וכללים כקוד

*יצירת מסמכים משפטיים וביטוי של היגיון משפטי כקוד*

<div dir="rtl">

| **פרויקט** | **מה הוא עושה** | **תחום שיפוט** | **רישיון** |
|---|---|---|---|
| **[AssemblyLine](https://github.com/SuffolkLITLab/docassemble-AssemblyLine)** 🇺🇸 | ערכת כלים לאוטומציה של טפסי בית משפט ב-docassemble | ארצות הברית | MIT |
| **[Blawx](https://github.com/Lexpedite/blawx)** | סביבה חזותית לכללים כקוד *(commit אחרון: 2024)* | עולמי | MIT |
| **[Catala](https://github.com/CatalaLang/catala)** | שפת תכנות ליישום נאמן של חוקים | עולמי | Apache-2.0 |
| **[Clarvia](https://github.com/clarvia-org/clarvia-graph)** 🌍 | רשימות פעולה והנחיות לאחר פטירה, עם מועדים משפטיים מגובי מקורות, על בסיס גרף ידע | עולמי | EUPL-1.2 |
| **[docassemble](https://github.com/jhpyle/docassemble)** | מערכת מומחה לראיונות מודרכים ולהרכבת מסמכים | עולמי | MIT |
| **[elder-fraud-toolkit](https://github.com/stepuplaw/elder-fraud-toolkit)** 🇺🇸 | יצירת מכתבי הקפאת אשראי בדפדפן לשלוש לשכות האשראי בארצות הברית, כולל מסלול ייפוי כוח ואפוטרופסות | ארצות הברית | MIT |
| **[Indigo](https://github.com/laws-africa/indigo)** | פלטפורמה לניהול חקיקה, לשילוב תיקונים בנוסח החוק ולפרסומו בפורמט Akoma Ntoso XML | עולמי | LGPL-3.0 |
| **[LEOS](https://code.europa.eu/leos/core)** 🇪🇺 | פלטפורמה לניסוח חקיקה בפורמט Akoma Ntoso XML | האיחוד האירופי | EUPL-1.2 |
| **[micar-whitepaper-linter](https://github.com/sebastianfoerste/micar-whitepaper-linter)** 🇪🇺 | חובות הגילוי שבנספחים I-III ל-MiCAR כבדיקות דטרמיניסטיות עם הפניות מדויקות | האיחוד האירופי | MIT |
| **[OpenFisca](https://github.com/openfisca/openfisca-core)** | מנוע למידול חקיקת מס וקצבאות | עולמי | AGPL-3.0 |
| **[python-docx-template](https://github.com/elapouya/python-docx-template)** | תבניות מבוססות Jinja2 ליצירת מסמכי Word | עולמי | LGPL-2.1 |

</div>

---

## חתימה דיגיטלית

*פלטפורמות חתימה אלקטרונית בקוד פתוח*

<div dir="rtl">

| **פרויקט** | **מה הוא עושה** | **תחום שיפוט** | **רישיון** |
|---|---|---|---|
| **[Documenso](https://github.com/documenso/documenso)** | חלופה ל-DocuSign לאירוח עצמי | עולמי | AGPL-3.0 |
| **[DocuSeal](https://github.com/docusealco/docuseal)** | פלטפורמה למילוי ולחתימה על מסמכים | עולמי | AGPL-3.0 |
| **[OpenSign](https://github.com/OpenSignLabs/OpenSign)** | חלופה ל-DocuSign עם אירוח עצמי | עולמי | AGPL-3.0 (חלקים ברישיון נפרד) |
| **[sign-cli](https://github.com/DrBaher/sign-cli)** | חתימה על PDF ללא חיבור לרשת, משורת הפקודה או דרך MCP, עם אימות ויומן ביקורת | עולמי | MIT |

</div>

---

## גילוי אלקטרוני ותביעות

*עיבוד, בדיקה ותיוג של ראיות*

<div dir="rtl">

| **פרויקט** | **מה הוא עושה** | **תחום שיפוט** | **רישיון** |
|---|---|---|---|
| **[Apache Tika](https://github.com/apache/tika)** | חילוץ טקסט ומטא-דאטה מיותר מ-1000 סוגי קבצים | עולמי | Apache-2.0 |
| **[doccano](https://github.com/doccano/doccano)** | תיוג טקסט לנתוני אימון ב-NLP | עולמי | MIT |
| **[FreeEed](https://github.com/shmsoft/FreeEed)** | עיבוד eDiscovery: ‏OCR, אינדוקס ומטא-דאטה | עולמי | Apache-2.0 |
| **[Label Studio](https://github.com/HumanSignal/label-studio)** | תיוג נתונים, מתאים גם לתיוג מסמכים משפטיים | עולמי | Apache-2.0 |

</div>

---

## ספריות NLP ומודלים משפטיים

*מודלי שפה וספריות שנבנו לטקסט משפטי*

<div dir="rtl">

| **פרויקט** | **מה הוא עושה** | **תחום שיפוט** | **רישיון** |
|---|---|---|---|
| **[Blackstone](https://github.com/ICLRandD/Blackstone)** | צינור spaCy לטקסט משפטי ארוך *(commit אחרון: 2021)* | עולמי | Apache-2.0 |
| **[InLegalBERT](https://github.com/Law-AI/pretraining-bert)** 🇮🇳 | מודלי BERT ומתכוני אימון לדין ההודי | הודו | MIT |
| **[LEGAL-BERT](https://huggingface.co/nlpaueb/legal-bert-base-uncased)** | מודלי BERT לחוזים, לפסיקת בית הדין האירופי לזכויות אדם ולדין האיחוד האירופי | האיחוד האירופי / עולמי | CC-BY-SA-4.0 |
| **[Legal-HeBERT](https://github.com/avichaychriqui/Legal-HeBERT)** 🇮🇱 | מודל BERT לטקסט משפטי וחקיקתי בעברית | ישראל | GPL-3.0 |
| **[LeXLMs](https://github.com/coastalcph/lexlms)** | קורפוסים ומשימות בחינה למודלי שפה משפטיים | רב-לשוני | לא צוין |
| **[LexNLP](https://github.com/LexPredict/lexpredict-lexnlp)** | חילוץ מידע מטקסט משפטי ב-Python‏ *(commit אחרון: 2023)* | עולמי | AGPL-3.0 |

</div>

---

## מאגרי נתונים ומדדים

*נתוני אימון והערכה לבינה מלאכותית משפטית*

<div dir="rtl">

| **מאגר** | **תוכן** | **כיסוי** | **מתאים במיוחד ל** |
|---|---|---|---|
| **[CaseHOLD](https://github.com/reglab/casehold)** 🇺🇸 | הלכות מתוך פסקי דין, כולל תוצאות בסיס | ארצות הברית | חשיבה משפטית |
| **[crowd-transcribe-v5](https://huggingface.co/datasets/ivrit-ai/crowd-transcribe-v5)** 🇮🇱 | 388 שעות דיבור מתומלל בעברית | ישראל | מודלי דיבור בעברית |
| **[CUAD](https://github.com/The-Atticus-Project/cuad)** | תיוג סעיפי חוזה, כולל קוד | עולמי | הבנת חוזים |
| **[Harvey LAB](https://github.com/harveyai/harvey-labs)** | משימות מעולם העבודה המשפטית, עם מסמכים ומחווני הערכה, וסביבה להרצת סוכנים ולמדידת ביצועיהם | עולמי | הערכת סוכני AI משפטיים |
| **[ivrit.ai datasets](https://github.com/ivrit-ai/ivrit.ai)** 🇮🇱 | פלטפורמה ליצירת מאגרי דיבור בעברית | ישראל | אימון מודלים בעברית |
| **[KanoonGPT Indian Case Laws](https://huggingface.co/datasets/KanoonGPT/indian-case-laws)** 🇮🇳 | נתוני מטא על 17.1 מיליון תיקים מבית המשפט העליון ומבתי המשפט הגבוהים בהודו, עם קישורים לפסקי הדין המקוריים; ללא הטקסט המלא (CC BY 4.0) | הודו | חיפוש וניתוח פסיקה |
| **[LegalBench](https://github.com/HazyResearch/legalbench)** | משימות של חשיבה משפטית | עולמי | חשיבה משפטית של מודלי שפה |
| **[LegalBench-RAG](https://github.com/zeroentropy-ai/legalbenchrag)** | מדד לאחזור מחוזים | עולמי | הערכת מערכות RAG |
| **[LexGLUE](https://github.com/coastalcph/lex-glue)** 🇪🇺🇺🇸 | מדד רב-משימתי | האיחוד האירופי / ארצות הברית | הבנת שפה משפטית |
| **[LEXTREME](https://arxiv.org/html/2301.13126v3)** 🌍 | משימות משפטיות רב-לשוניות | 24 שפות | הערכה חוצת שפות |
| **[MultiLegalPile](https://huggingface.co/datasets/joelniklaus/Multi_Legal_Pile)** 🌍 | קורפוס משפטי רב-לשוני | 24 שפות | מודלים רב-לשוניים |
| **[Pile of Law](https://github.com/Breakend/PileOfLaw)** 🇺🇸 | טקסטים משפטיים ומנהליים | ארצות הברית | אימון מודלי שפה |

</div>

---

## אבני בניין כלליות

*לא ייעודיות למשפט, אך שימושיות בפרויקטים משפטיים. הרשימה קצרה במכוון.*

<div dir="rtl">

| **פרויקט** | **מה הוא עושה** | **שימוש** | **רישיון** |
|---|---|---|---|
| **[CrewAI](https://github.com/crewAIInc/crewAI)** | תשתית לסוכני AI מבוססי תפקידים | AI ו-RAG | MIT |
| **[Docling](https://github.com/docling-project/docling)** | ניתוח של PDF, ‏DOCX, ‏PPTX ו-HTML | מסמכים ו-OCR | MIT |
| **[ExifTool](https://github.com/exiftool/exiftool)** | קריאה וכתיבה של מטא-דאטה בקבצים | מסמכים ו-OCR | GPL-3.0 |
| **[faster-whisper](https://github.com/SYSTRAN/faster-whisper)** | מימוש מהיר יותר של Whisper | תמלול | MIT |
| **[Haystack](https://github.com/deepset-ai/haystack)** | צינורות לחיפוש במסמכים ולמענה על שאלות | AI ו-RAG | Apache-2.0 |
| **[Hugging Face Transformers](https://github.com/huggingface/transformers)** | ערכת כלים להרצה ולכוונון של מודלי transformer | NLP | Apache-2.0 |
| **[ivrit.ai Whisper Turbo](https://huggingface.co/ivrit-ai/whisper-large-v3-turbo-ct2)** 🇮🇱 | מודל Whisper מכוונן לעברית | תמלול | Apache-2.0 |
| **[LangChain](https://github.com/langchain-ai/langchain)** | תשתית ליישומי LLM ולסוכנים | AI ו-RAG | MIT |
| **[LlamaIndex](https://github.com/run-llama/llama_index)** | תשתית נתונים ליישומי LLM על מסמכים | AI ו-RAG | MIT |
| **[Logseq](https://github.com/logseq/logseq)** | ניהול ידע עם דגש על פרטיות | רשימות | AGPL-3.0 |
| **[markitdown](https://github.com/microsoft/markitdown)** | המרת PDF, ‏DOCX, ‏PPTX ועוד ל-Markdown | מסמכים ו-OCR | MIT |
| **[Microsoft Agent Framework](https://github.com/microsoft/agent-framework)** | תשתית לריבוי סוכנים; מחליפה את AutoGen שהועבר לארכיון | AI ו-RAG | MIT |
| **[Notesnook](https://github.com/streetwriters/notesnook)** | פתקים בהצפנה מקצה לקצה | רשימות | GPL-3.0 |
| **[OCRmyPDF](https://github.com/ocrmypdf/OCRmyPDF)** | הוספת שכבת טקסט לחיפוש בקובצי PDF סרוקים | מסמכים ו-OCR | MPL-2.0 |
| **[Ollama](https://github.com/ollama/ollama)** | הרצת מודלי שפה באופן מקומי, שימושי למסמכים חסויים | AI ו-RAG | MIT |
| **[paperless-ngx](https://github.com/paperless-ngx/paperless-ngx)** | ניהול מסמכים באירוח עצמי | מסמכים ו-OCR | GPL-3.0 |
| **[pdfplumber](https://github.com/jsvine/pdfplumber)** | חילוץ טקסט, טבלאות ומטא-דאטה מקובצי PDF | מסמכים ו-OCR | MIT |
| **[pgvector](https://github.com/pgvector/pgvector)** | הרחבת חיפוש וקטורי ל-PostgreSQL | AI ו-RAG | PostgreSQL |
| **[Qdrant](https://github.com/qdrant/qdrant)** | מסד נתונים וקטורי לחיפוש סמנטי | AI ו-RAG | Apache-2.0 |
| **[Sentence Transformers](https://github.com/huggingface/sentence-transformers)** | ייצוגי טקסט וקטוריים לחיפוש סמנטי | NLP | Apache-2.0 |
| **[spaCy](https://github.com/explosion/spaCy)** | NLP ברמה תעשייתית ב-Python | NLP | MIT |
| **[Stirling-PDF](https://github.com/Stirling-Tools/Stirling-PDF)** | ארגז כלים ל-PDF באירוח עצמי | מסמכים ו-OCR | MIT (חלקים קנייניים) |
| **[Tesseract](https://github.com/tesseract-ocr/tesseract)** | מנוע OCR התומך ביותר מ-100 שפות | מסמכים ו-OCR | Apache-2.0 |
| **[Whisper](https://github.com/openai/whisper)** | זיהוי דיבור רב-לשוני | תמלול | MIT |
| **[WhisperX](https://github.com/m-bain/whisperX)** | Whisper עם חותמות זמן למילים וזיהוי דוברים | תמלול | BSD-2-Clause |

</div>

---

## למידה, קהילות ואוספים

*איפה ללמוד עוד ולהכיר אנשים בתחום*

<div dir="rtl">

| **משאב** | **התמקדות** | **סוג** |
|---|---|---|
| **[Awesome Legal Data](https://github.com/openlegaldata/awesome-legal-data)** | מאגרי נתונים ומשאבים לעיבוד טקסט משפטי | רשימה |
| **[Awesome Legal NLP](https://github.com/maastrichtlawtech/awesome-legal-nlp)** | מחקר ב-NLP משפטי | רשימה |
| **[Awesome Legaltech Israel](https://github.com/chen-friedman/awesome-legaltech-israel)** 🇮🇱 | הדין הישראלי: חקיקה, נתוני בתי משפט, שרתי MCP, סקילים לסוכנים ו-NLP משפטי בעברית | רשימה |
| **[EOLE Conference](https://eolevent.eu)** 🇪🇺 | כנס אירופי למשפט קוד פתוח ותוכנה חופשית | כנס |
| **[Free Law Project](https://github.com/freelawproject)** 🇺🇸 | נתונים ותוכנה משפטיים פתוחים | ארגון |
| **[Legal ML Datasets](https://github.com/neelguha/legal-ml-datasets)** | מאגרי נתונים ומשימות ללמידת מכונה משפטית | רשימה |
| **[Stanford CodeX](https://law.stanford.edu/codex-the-stanford-center-for-legal-informatics/)** 🇺🇸 | מרכז לאינפורמטיקה משפטית; מארח את כנס FutureLaw | מרכז מחקר |

</div>

---

## תרומה

הצעות יתקבלו בברכה. כללי ההכללה ומבנה הרשומה מפורטים ב-[CONTRIBUTING.md](CONTRIBUTING.md) (באנגלית). לאחר הקריאה, פתחו pull request.

---

## רישיון

<div align="center">

[![CC0](https://licensebuttons.net/p/zero/1.0/88x31.png)](http://creativecommons.org/publicdomain/zero/1.0/)

**CC0 1.0 Universal** – ללא זכויות שמורות. 

*אתם מוזמנים להעתיק, לערבב ולבנות על הרשימה הזו.*

`על ידי תרומה, אתם מסכימים לרשות את התרומה שלכם תחת CC0.`

</div>

---

<div align="center">

### **קרדיטים**

**נוצר על ידי [Chen Friedman](https://www.linkedin.com/in/chenfriedman/)**  
**מופעל על ידי [Lawcal AI](https://lawcal.ai)**

---

**תנו כוכב למאגר אם מצאתם אותו שימושי!**

[![GitHub Stars](https://img.shields.io/github/stars/chen-friedman/awesome-legaltech?style=for-the-badge&logo=github)](https://github.com/chen-friedman/awesome-legaltech/stargazers)

**נוצר באהבה עבור קהילת הטכנולוגיה המשפטית**

</div>
