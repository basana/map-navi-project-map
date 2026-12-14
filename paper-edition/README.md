# Koblenz Christmas Markets 2026 · A6
**В печать · B 05.1** · [PDF CMYK](release/Koblenz-2026-A6-B-CMYK.pdf) · [ZIP для типографии](release/Koblenz-2026-A6-B-CMYK.zip?raw=true) · [Проба A4](version-B/preview/check-A4.pdf)

**Фотоверсии 05.1 A и B · 14 декабря 2026**

[PDF A](preview/proof.pdf) · [Проверка на A4](preview/check-A4.pdf) · [ZIP](preview/paper-edition.zip?raw=true) · [Статус и источники](STATUS.md)

### B · Рисунки с выбранного плаката
[PDF B](version-B/preview/proof.pdf) · [Проба на A4](version-B/preview/check-A4.pdf) · [SVG](version-B/layouts/front.svg) · [CMYK](version-B/print/pair-A6-CMYK.pdf) · [RGB](version-B/print/pair-A6.pdf)

![Карта B](version-B/preview/front.png)

### A · Отдельные миниатюры из ZIP
![Карта A](preview/front.png)

### Общий фотооборот
![Оборот](preview/back.png)

## Для типографии
Согласуйте профиль и требования к PDF. Выберите одну версию и один профиль. Ниже файлы A. Файлы B находятся в [version-B/print](version-B/print). Лист 154 × 111 мм, вылеты 3 мм, обрезка 148 × 105 мм. Текст в кривых. Без меток. [Памятка на немецком](print/DRUCK.md) · [Отчёт проверки](print/preflight.json).

|Профиль|Обе стороны|Карта|Оборот|
|---|---|---|---|
|CMYK FOGRA39, мелованная бумага|[PDF](print/pair-A6-CMYK.pdf)|[PDF](print/front-A6-CMYK.pdf)|[PDF](print/back-A6-CMYK.pdf)|
|RGB с конвертацией в типографии|[PDF](print/pair-A6.pdf)|[PDF](print/front-A6.pdf)|[PDF](print/back-A6.pdf)|

Перед тиражом проверьте живой оттиск. Для домашней пробы печатайте check-A4.pdf при 100% на листе А4. Отрезок под макетами должен быть 100 мм. Проверьте камерой QR и читаемость карты. Подгонку под лист отключите.

## Сборка
Python 3.12, Inkscape, Ghostscript, Liberation Sans и Noto Serif. Georgia выбрана первой в SVG. При установке Georgia перепроверьте длину строк. Рабочий каталог paper-edition.

    python3 -m pip install -r requirements.txt
    bash scripts/variants.sh
    python3 -m http.server 3000

Открыть /preview/. Для prepress.py требуется FOGRA39L_coated.icc из TeX Live colorprofiles. Путь задаётся переменной FOGRA39. Скрипт переводит контуры и встроенные RGB-изображения в CMYK, сохраняя маски прозрачности. Контролирует эффективное разрешение каждого изображения после размещения, размеры, отсутствие шрифтов и чтение QR. После изменения материалов повторно выпустите все PDF и проверьте отчёт. Для архива из корня репозитория после коммита выполните `git archive -o paper-edition/preview/paper-edition.zip HEAD paper-edition`. Сам ZIP исключён из вложения.

## Замена иллюстраций
[Лицевой SVG](layouts/front.svg) и [оборот](layouts/back.svg) самодостаточны. В Inkscape откройте слой Miniatures, выберите группу mini-1…10, измените размер, положение или рисунок. Сохраняйте ручные правки отдельно от генерируемого каталога layouts.

Для замены PNG используйте исходные имена в assets/miniatures или таблицу png_names в scripts/art.py. Остальные миниатюры 02, 04 и 06 читаются из SVG с viewBox 0 0 100 100. Положение и ширина каждой миниатюры задаются в positions в scripts/build.py в миллиметрах от левого верхнего угла листа с вылетами. Запасные векторные символы сохранены.

Семь фотографий assets/photos/market-01.jpg…market-07.jpg по порядку рынков. Кадр 33,5 × 13 мм, минимум 396 × 154 px, sRGB. Слои Postcards и Seal используют assets/postcards/collection-1.jpg и assets/branding/seal.jpg с обтравочными контурами в SVG. При замене проверьте границы кадра и масштаб. Исходная версия с векторными сценами доступна в коммите dbd1aad9258c1e4eeaf5e5bcb5028e5011cdac47.

## Геоданные
OSM API 13.12.2026, © OpenStreetMap contributors, [ODbL 1.0](https://www.openstreetmap.org/copyright). Геоданные OSM распространяются по ODbL. Исходные запросы
- https://api.openstreetmap.org/api/0.6/map?bbox=7.588,50.355,7.611,50.369
- https://api.openstreetmap.org/api/0.6/way/873281528/full (замыкание внешнего контура реки)

scripts/data.py объединяет XML/OSM и gzip в source/osm по типу и ID, предпочитает большую версию. Пользовательские файлы сначала сверить отдельно, проверить совпадения версий. При изменении охвата перепроверить кольца, подписи и контрольные ID. Локальная равнопромежуточная проекция около 50,36° с. ш., север сверху. source/geojson/review.geojson содержит маршрут, точки Navigator с расстояниями до полигонов OSM и линии причалов. Проверки сборки включают пересечения со зданиями и чтение QR из рендера.

## Импорт 13 декабря
В source/osm хранится только объединённый koblenz.osm.gz. Для повторного импорта из двух оригиналов в каталоге paper-edition выполните

    git show 7bc42f4:paper-edition/source/osm/api.osm.gz > /tmp/api.osm.gz
    git show 7bc42f4:paper-edition/source/osm/river.osm.gz > /tmp/river.osm.gz
    python3 scripts/merge.py /path/map.osm.xml "/path/map.osm 2.xml" /tmp/api.osm.gz /tmp/river.osm.gz
    python3 scripts/build.py

Контрольные суммы в source/merge.txt относятся к распакованным данным. Совпадающие тип, ID и версия с разным содержимым останавливают импорт.

Крепость на правом берегу — assets/miniatures/11.svg с viewBox 0 0 100 56. Масштаб и положение задаёт группа fortress-art в слое Ehrenbreitstein. Контур находится в source/geojson/fortress.geojson.
