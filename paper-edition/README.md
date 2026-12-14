# Koblenz Christmas Markets 2026 · A6
**Иллюстрированная версия 03.2 · 14 декабря 2026**

[Просмотр на телефоне](preview/proof.pdf) · [Проверка на A4](preview/check-A4.pdf) · [ZIP](preview/paper-edition.zip?raw=true) · [Статус и источники](STATUS.md)

![Карта](preview/front.png)
![Оборот](preview/back.png)

## Для типографии
Согласуйте профиль и требования к PDF. Два варианта одного изделия, передавать только один. Лист 154 × 111 мм, вылеты 3 мм, обрезка 148 × 105 мм. Текст в кривых. Без меток. [Памятка на немецком](print/DRUCK.md) · [Отчёт проверки](print/preflight.json).

|Профиль|Обе стороны|Карта|Оборот|
|---|---|---|---|
|CMYK FOGRA39, мелованная бумага|[PDF](print/pair-A6-CMYK.pdf)|[PDF](print/front-A6-CMYK.pdf)|[PDF](print/back-A6-CMYK.pdf)|
|RGB с конвертацией в типографии|[PDF](print/pair-A6.pdf)|[PDF](print/front-A6.pdf)|[PDF](print/back-A6.pdf)|

Перед тиражом проверьте живой оттиск. Для домашней пробы печатайте check-A4.pdf при 100% на листе А4. Отрезок под макетами должен быть 100 мм. Проверьте камерой QR и читаемость карты. Подгонку под лист отключите.

## Сборка
Python 3.12, Inkscape, Ghostscript, Liberation Sans и Noto Serif. Georgia выбрана первой в SVG. При установке Georgia перепроверьте длину строк. Рабочий каталог paper-edition.

    python3 -m pip install -r requirements.txt
    python3 scripts/build.py
    python3 scripts/prepress.py
    python3 -m http.server 3000

Открыть /preview/. Для prepress.py требуется FOGRA39L_coated.icc из TeX Live colorprofiles. Путь задаётся переменной FOGRA39. Скрипт предназначен для этой векторной палитры и останавливается на растрах. Для фотоверсии используйте цветоуправляемый экспорт типографии из RGB. После изменения материалов повторно выпустите все PDF и проверьте отчёт. Для архива из корня репозитория после коммита выполните `git archive -o paper-edition/preview/paper-edition.zip HEAD paper-edition`. Сам ZIP исключён из вложения.

## Замена иллюстраций
[Лицевой SVG](layouts/front.svg) и [оборот](layouts/back.svg) самодостаточны. В Inkscape откройте слой Miniatures, выберите группу mini-1…10, измените размер, положение или рисунок. Сохраняйте ручные правки отдельно от генерируемого каталога layouts.

Для воспроизводимой замены измените файл assets/miniatures/01.svg…10.svg. Используйте прозрачный viewBox 0 0 100 100, простые векторные контуры без внешних ссылок и повторяющихся ID. Первые семь номеров совпадают с рынками, далее вертеп, памятник и базилика. Список positions в scripts/build.py задаёт центр и ширину в мм от верхнего левого угла с вылетом. Рисунки на обороте используют те же файлы. Слои Postcards и Seal независимы.

Каждую сцену на обороте можно заменить файлом assets/photos/01.jpg…07.jpg или PNG. Подготовьте кадр 33,5 × 13 мм, минимум 396 × 154 px, права на коммерческую печать обязательны. Тексты находятся в scripts/build.py.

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
