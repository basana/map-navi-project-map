# MAP NAVI — Full Bottom Panel Preview

This is an isolated browser preview copied from:

- Source repository: https://github.com/basana/turret-tales-preview
- Source branch: `map-navi-interaction-build-2026-11-25`
- Source commit: `65facc6fa1f5150deb174d4fab816e3be4ae8059`

Preview path: https://basana.github.io/map-navi-project-map/full-panel-preview/

## Restoration changes

- Re-hosted the page and its panel module together under this Project Map Pages site.
- Replaced the stale JavaScript URL that pointed to the rejected experimental Preview.
- Gave this preview its own manifest.
- Restored all five panel snap states: compact, quarter, third, half, full. The original source CSS defined quarter and half, but both state helpers and drag snap points only allowed compact / third / full.

## Boundaries

- This is a separate development Preview. It is not Production and is not the GPS/My Ship Preview.
- The original `<base href="https://turrettales.de/">` is retained because the source app loads its established image and content assets from the public site. No files on that site are changed.
- No Production deployment, merge, or Netlify action is performed.
- Runtime and real-device testing remain pending. A successful Pages deployment does not equal iPhone/iPad approval.

## Known follow-up checks

1. Confirm map loads and the panel module returns HTTP 200.
2. Test drag and tap through all five panel heights.
3. Test Places / My Ship / Toilets / Pharmacy switching.
4. Test castle cards, POI cards, map focus and detail panel.
5. Check portrait and landscape on iPhone/iPad.
6. Confirm map movement/visual offset while the sheet expands; the source currently calls Leaflet `invalidateSize()`, but smooth upward map shifting is not yet verified.
