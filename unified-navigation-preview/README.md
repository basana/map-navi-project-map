# MAP NAVI · Unified regional navigation Preview

- [Mosel map](./mosel.html#mapPanel)
- [Winningen Light Edition](./walks.html)
- [Winningen Dark Edition](./walks-prospekt.html)

In either Winningen edition, enter the guide and use the route-map button for the walking map or the winery tab for the winery map.

## Source and adaptation

The published STANDARD NAVI HTML at [turret-tales-preview](https://basana.github.io/turret-tales-preview/) was checked byte-for-byte against `basana/turret-tales-preview@595f8df38df4e36db2f61e3002aed0528803b0ad:index.html`. The regional pages and artwork come from `basana/turret-tales-christmas@a1ffe60c6b515a744df64415fc3389c73cc206f3`.

`standard-map-math.js` reuses STANDARD NAVI distance, compass, formatting and POI layer functions. The POI layer accepts the regional focus callback in place of its original global toast. `standard-navigation.js` adapts its Follow/Free View state, initial GPS fit, subsequent position updates, POI focus and Reset to the region-owned Leaflet maps. It places search and compact controls above the map and the horizontal POI rail below it. Reset restores the regional overview. A first GPS fix more than 2 km from a regional point keeps the regional map in Free View. Follow remains available.

Regional pages retain their own routes, POI, imagery, navigation tabs and styles. Existing Winningen route lines are schematic and remain labelled as such. Tile imagery is requested from OpenStreetMap. This directory uses the existing Project Map GitHub Pages workflow.

## Service locations

The shared pharmacy and toilet data is a static regional selection from the [Geofabrik Rheinland-Pfalz extract](https://download.geofabrik.de/europe/germany/rheinland-pfalz.html), downloaded on 8 December 2026. Data © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright), ODbL 1.0; each entry retains the OSM element identifier. In Winningen, the municipal [Nette Toilette list](https://winningen.de/leben/nette-toilette/) was matched to mapped venues at corresponding addresses. These points represent the participating facilities, not individual restroom entrances.

The dashed line is a straight line from GPS to the nearest mapped result in the active service category. It can cross water; it is not a walking route. Current opening hours and emergency pharmacy duty are outside this dataset.
