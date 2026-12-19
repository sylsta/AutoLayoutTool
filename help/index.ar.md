---
hide:
  - navigation
---

# AutoLayoutTool

![شعار AutoLayoutTool](assets/AutoLayoutTool_logo.png){ align=left width=96 }

**AutoLayoutTool** إضافة لبرنامج QGIS تنشئ تصميمًا للطباعة بنقرة واحدة: خريطة للمنطقة المختارة، مع مفتاح
للخريطة ومقياس واتجاه الشمال. يُحسب حجم الخريطة لتشغل الصفحة داخل الهوامش، ويتبع اتجاه الصفحة (عمودي أو
أفقي) شكل المنطقة.

[البدء السريع](quickstart.md){ .md-button .md-button--primary }
[التثبيت](install.md){ .md-button }

![AutoLayoutTool أثناء العمل](https://raw.githubusercontent.com/sylsta/AutoLayoutTool/main/AutoLayoutTool/resources/help/AutoLayoutTool_visual_demo.gif)

## ثلاث طرق لاختيار المنطقة

| الوضع | منطقة الخريطة |
|---|---|
| الرقعة الحالية | ما تعرضه خريطة QGIS |
| مستطيل | مستطيل يُرسم على الخريطة |
| رقعة الطبقات | رقعة الطبقات المحددة في قائمة، مع مساحة محيطة بها |

انظر [إنشاء تصميم](usage/create.md) و[رقعة الطبقات](usage/layers.md).

## الميزات الرئيسية

- اتجاه الصفحة يُختار حسب شكل المنطقة؛ وحجم الصفحة يؤخذ من الإعدادات أو من الحجم الافتراضي في QGIS.
- خريطة بأكبر حجم ممكن داخل الهوامش، في وسط الصفحة.
- مفتاح خريطة بالطبقات والمجموعات الظاهرة، ومقياس بوحدة مناسبة (م، كم، قدم، ميل)، واتجاه الشمال.
- ركن الخريطة لكل عنصر، وعنوان مفتاح الخريطة، والهامش، واسم التصميم، وحجم الصفحة، كلها قابلة للضبط في
  [الإعدادات](usage/settings.md).
- مقياس مُقرَّب (1:25 000 أو 1:50 000…) ومفتاح خريطة مقتصر على ما تعرضه الخريطة؛ ويمكن تعطيل كليهما.
- QGIS من 3.0 إلى 4.99، وواجهة بالإسبانية والإنجليزية والإيطالية والبرتغالية والروسية والصينية والعربية
  والفرنسية واليونانية.

## كيفية الاستشهاد

إذا استخدمت AutoLayoutTool في عملك، يُرجى الاستشهاد به هكذا:

> Théry, S. *AutoLayoutTool: one-click print layout creator for QGIS* [QGIS plugin]. CNRS, UMR 5281
> ART-Dev. <https://doi.org/10.13140/RG.2.2.25576.55047/1>

أضف رقم النسخة المستخدمة. يحتوي ملف [CITATION.cff](https://github.com/sylsta/AutoLayoutTool/blob/main/CITATION.cff) على كل بيانات الاستشهاد؛ وفي GitHub
يعطي زر *Cite this repository* المرجع بصيغتي APA وBibTeX.

المؤلف: Sylvain Théry ([ORCID](https://orcid.org/0000-0001-5511-7343), [HAL](https://cv.hal.science/sylvain-thery),
[Google Scholar](https://scholar.google.fr/citations?user=n4aZu84AAAAJ)).
