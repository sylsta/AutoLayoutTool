---
hide:
  - navigation
---

# AutoLayoutTool

![Логотип AutoLayoutTool](assets/AutoLayoutTool_logo.png){ align=left width=96 }

**AutoLayoutTool** — модуль QGIS, который создаёт макет для печати одним щелчком: карту выбранной области
с легендой, масштабной линейкой и стрелкой севера. Размер карты рассчитывается так, чтобы она заполняла
страницу в пределах полей, а ориентация страницы (книжная или альбомная) следует форме области.

[Быстрый старт](quickstart.md){ .md-button .md-button--primary }
[Установка](install.md){ .md-button }

![AutoLayoutTool в работе](https://raw.githubusercontent.com/sylsta/AutoLayoutTool/main/AutoLayoutTool/resources/help/AutoLayoutTool_visual_demo.gif)

## Три способа выбрать область

| Режим | Область карты |
|---|---|
| Текущий охват | То, что показывает карта QGIS |
| Прямоугольник | Прямоугольник, нарисованный на карте |
| Охват слоёв | Охват слоёв, отмеченных в списке, с отступом вокруг |

См. [Создание макета](usage/create.md) и [Охват слоёв](usage/layers.md).

## Основные возможности

- Ориентация страницы по форме области; размер страницы из настроек или размер QGIS по умолчанию.
- Карта максимального размера в пределах полей, по центру страницы.
- Легенда с видимыми слоями и их группами, масштабная линейка в подходящих единицах (м, км, фут, миля),
  стрелка севера.
- Угол карты для каждого элемента, заголовок легенды, поля, название макета и размер страницы
  настраиваются в [Настройках](usage/settings.md).
- Округлённый масштаб (1:25 000, 1:50 000…) и легенда только с тем, что видно на карте; обе функции можно
  отключить.
- QGIS от 3.0 до 4.99; интерфейс на английском, арабском, греческом, испанском, итальянском, китайском,
  португальском, русском и французском языках.

## Как цитировать

Если вы используете AutoLayoutTool в своей работе, пожалуйста, ссылайтесь на него так:

> Théry, S. *AutoLayoutTool: one-click print layout creator for QGIS* [QGIS plugin]. CNRS, UMR 5281
> ART-Dev. <https://doi.org/10.13140/RG.2.2.25576.55047/1>

Укажите использованную версию. Файл [CITATION.cff](https://github.com/sylsta/AutoLayoutTool/blob/main/CITATION.cff) содержит все метаданные для цитирования;
на GitHub кнопка *Cite this repository* даёт ссылку в форматах APA и BibTeX.

Автор: Sylvain Théry ([ORCID](https://orcid.org/0000-0001-5511-7343), [HAL](https://cv.hal.science/sylvain-thery),
[Google Scholar](https://scholar.google.fr/citations?user=n4aZu84AAAAJ)).
