# Koblenz Christmas Markets 2026 · A6

**Draft 02 · Для просмотра на телефоне**

[Лицевая сторона](preview/front.png) · [Оборот](preview/back.png) · [PDF 1:1](preview/proof.pdf) · [Комплект Draft 02 (ZIP)](preview/paper-edition.zip?raw=true)

![Карта](preview/front.png)
![Оборот](preview/back.png)

Архив содержит снимок 71d6c0e. Это проба для проверки, к печати пока не утверждена.

Из каталога paper-edition, Python 3.12, Inkscape, Liberation Sans, Georgia (резерв Noto Serif).

    python3 -m pip install -r requirements.txt
    python3 scripts/build.py
    python3 -m http.server 3000

Открыть /preview/. PDF proof печатать при 100% без подгонки. PNG с обрезкой до A6. В print — RGB-пробы с вылетом 3 мм по периметру, надписи переведены в кривые. До выбора типографии не передавать. Для архива из корня репозитория после коммита выполнить `git archive -o paper-edition/preview/paper-edition.zip HEAD paper-edition`.

Сборка перезаписывает layouts, PNG и PDF. Сохраняйте ручные правки отдельно. Редактируйте тексты и координаты в scripts/build.py. В SVG слой Miniatures содержит группы mini-1…10 в порядке ТЗ, отдельно менять transform и содержимое. Для финала заменить ромбы изображениями, проверить привязки и кадрирование. Фотографии 33,5 × 13 мм требуют минимум 396 × 154 px после кадрирования.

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
