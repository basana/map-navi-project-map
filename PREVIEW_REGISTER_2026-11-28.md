# MAP NAVI — Preview Register

**Updated:** 2026-12-08  
**Purpose:** Permanent handoff record. This file is the canonical place to recover Preview addresses, source branches, and the distinction between published standard builds and suspended design experiments.

## A. Published standard MAP NAVI Preview — 28 Nov

- **Published standard Preview:** https://basana.github.io/turret-tales-preview/
- **Repository:** https://github.com/basana/turret-tales-preview
- **Published baseline recorded in the previous register:** branch `main`, commit `595f8df38df4e36db2f61e3002aed0528803b0ad`.
- **Important:** this is the conventional MAP NAVI website-style interface. It is not the Apple-style Full Bottom Panel experiment.
- Keep this build separate from the suspended Apple-style branch described in section B.

## B. Suspended design experiment — MAP NAVI Apple-style / Full Bottom Panel

- **Status:** work was paused on 25–26 Nov 2026 so that the standard MAP NAVI version could be completed and published. This experiment is a source snapshot, not a currently published, confirmed iPhone Preview.
- **Canonical repository:** https://github.com/basana/turret-tales-preview
- **Canonical, clearly named branch:** `map-navi-apple-style-full-bottom-panel`
- **Branch URL:** https://github.com/basana/turret-tales-preview/tree/map-navi-apple-style-full-bottom-panel
- **Verified HEAD:** `f5f52eac2185694da9c8b659a335524721c34a3b` (26 Nov 2026, 08:49 UTC).
- **Panel module:** https://github.com/basana/turret-tales-preview/blob/map-navi-apple-style-full-bottom-panel/map-navi-full-panel.js
- **Contents:** full-screen map, top category rail, expandable bottom sheet with compact / quarter / third / half / full states, object-detail panel, nested horizontal card track, and My Ship / Toilets / Pharmacy interactions.
- **Legacy branch name:** `map-navi-interaction-build-2026-11-25`. It is retained as a historical pointer because the connected GitHub actions do not expose a native branch-rename operation. The new canonical branch above was created at the exact same HEAD SHA; it does not alter or delete the legacy branch.
- **Original experiment/deployment history:** the experimental deployment repository was `basana/turret-tales-experimental-preview`. On 25 Nov it hosted the design experiment. On 26 Nov at 08:55 UTC the deployment was switched back to the ordinary MAP NAVI build (commit `d105d8293c358bece3eb1ab192de2f2616302031`, message: “Switch safe preview back to ordinary MAP NAVI build”). Later updates at that same URL therefore do not represent the Apple-style experiment.
- **Historical experiment URL (not currently valid for Apple-style testing):** https://basana.github.io/turret-tales-experimental-preview/
- **Testing rule:** do not give the user a live Preview URL for this experiment until a separate isolated deployment is built from the canonical branch above and its deployed files are verified against the branch HEAD.

## C. URL that must not be mistaken for Apple-style

- **URL:** https://basana.github.io/map-navi-project-map/full-panel-preview/
- This URL was previously recorded as a restored Full Bottom Panel Preview. That identification was incorrect.
- It must not be presented as the suspended Apple-style build. The current record does not establish that its deployed contents match the Apple-style branch.
- Do not use this URL for Apple-style iPhone testing unless a fresh deployment audit proves that the page and its loaded JavaScript module match section B's canonical branch and HEAD.

## D. Project Map graph rendering repair — 29 Nov 2026

- **Fix commit:** https://github.com/basana/map-navi-project-map/commit/647972544ee02cea440fcdde1cb93004ae89bb27
- **Root cause:** a literal backslash-n sequence had been inserted outside a JavaScript string inside `renderDashboard()`, making the entire Project Map inline script fail to parse. The graph coordinate gap for the `spatial` group was also repaired and the SVG/canvas height extended.
- **Pages workflow:** Run #95 succeeded (21 seconds).
- **Browser verification:** https://agent.tinyfish.ai/runs/99811104-0b16-4081-b31d-e377ac8124ea
- **Result:** Dashboard and graph both render; 31 nodes and 32 connections are visible; both spatial nodes are present and open their details; no JavaScript errors were observed.

## E. X-MAP+Card — Christmas Edition 2026 (14 December)

- [Production](https://turrettales.de/) · [Postcards](https://turrettales.de/postcards/) · 14.12.2026 · Владелец опубликовал навигатор и магазин через Netlify Drop. Обе страницы HTTP 200, совпали 29 файлов обновления. Chromium 320/390/768/1280 px, 19 изображений с увеличением, 10 товаров, суммы и ссылки WhatsApp и email без отправки. Stripe и PayPal отключены.
- [Навигатор с магазином](https://basana.github.io/map-navi-project-map/x-map-card/navi/?mode=xmas) · Изолированная сборка на базе 3bff0c2. Вторая вкладка открывает магазин внутри навигатора. В рождественском режиме обращение перенесено в контакты, подпись скрыта, быстрые кнопки перенесены в замки. Убраны рейсы 28–30 ноября из поиска и списка. Без Netlify.

- [Интернет-Preview](https://basana.github.io/map-navi-project-map/x-map-card/) · [GitHub](https://github.com/basana/turret-tales-preview/commit/82a1c3569649226e97e5e6e7b7418167ac2bd4a3)
- 14.12.2026 · X-MAP+Card 82a1c3569649226e97e5e6e7b7418167ac2bd4a3. WebP извлечены без перекодирования из postcards/index.html коммита fba8dcd. Проверено в Chromium на ширинах 320/390/768/1280 px. Все 19 изображений увеличиваются, 10 товаров, цены 3/8/9 €, WhatsApp и email. Оплата отключена. Production и Netlify без изменений.

### 14 December · earlier draft

- [Интернет-Preview](https://basana.github.io/map-navi-project-map/x-map-card/) · [Исходники](https://github.com/basana/turret-tales-preview/commit/0ed86e0712934511e9aa5c55657d6a1b393a3120). Копия postcards.html в x-map-card/index.html. Наборы показаны фрагментами рекламного JPG PAPER EDITION, без изменения файла. Оригиналы восьми открыток и две композиции ожидаются. WebKit и Chromium 320/390/768/1280 px, 10 позиций, суммы и ссылки WhatsApp и email. Оплата отключена. Netlify не затронут.

### 13 December

- [Owner Cloud Preview](https://06ac5cada52481919e2e1ea0c07722b3--3000--preview.chatgpt.site/postcards.html) · [Shop commit](https://github.com/basana/turret-tales-preview/commit/77299ace211c192d48f6b33edd47ae410c497f9b)
- 13.12.2026 · Проверен магазин 77299ace211c192d48f6b33edd47ae410c497f9b. Открытка 3 €, Rhine Castles 8 €, Koblenz 9 €. WhatsApp и email, количество 1–99. PayPal и Stripe — Coming Soon. Chromium 320/390/768/1280 px, 10 позиций, суммы и ссылки проверены без отправки. Cloud Preview доступен владельцу во время работы среды. Изображения отсутствуют.
- Pending original artwork, approved set compositions and physical device checks. No Netlify deploy.

### Historical record (2 December)

- **Status:** source changes committed; NOT yet a live branch-specific Preview; no iPhone/iPad test or approval. Do not send the ordinary Pages URL as if it represented Christmas Edition.
- **Source repository:** https://github.com/basana/turret-tales-preview
- **Source branch:** `feature/christmas-edition-2026`
- **Source branch HEAD (verified):** `107134494e722fa39ce2b3e436d541e45fd53006`
- **Source from:** `map-navi-interaction-build-2026-11-25` at `f5f52eac2185694da9c8b659a335524721c34a3b`
- **New files:** `postcards.html` (gallery/zoom/WhatsApp/email), `postcards-data.json` (empty until real author originals/prices are supplied).
- **Changes:** seasonal mode locked; Classic switch absent; simplified primary tabs, local panel `./map-navi-full-panel.js`, relative base and manifest, own service-worker cache; local Christmas artwork used for splash.
- **Known blockers:** existing GitHub Pages URL `https://basana.github.io/turret-tales-preview/` is documented as publishing `main`, *not* this feature branch. Many Christmas market JPG/WebP files are missing from the preview repository. The existing monolithic `index.html` still contains dormant Classic/castle/wine/Premium code; full lightweight extraction pending.
- **Preview URL:** NONE CONFIRMED. Branch link is source only, not a Preview.
- **Testing:** source files fetch OK, all inline JavaScript blocks syntactically compile; runtime, map/GPS/ship/POI, network and device tests NOT performed.
- **Next:** isolate and verify a genuinely independent GitHub Preview without altering the existing standard/Apple style deployment; resolve required local assets and tests before release. Netlify/Production untouched.
- **Last verified project record:** 2 December 2026, 14:00:09 Europe/Berlin.

## Operating rule — never lose Preview identity again

For every Preview update, record all of the following in this file and the Project Map:
1. Exact interface identity: Standard / GPS-My Ship / Apple-style Full Bottom Panel / other named candidate.
2. Preview URL, and whether it is currently live.
3. Source repository and canonical branch.
4. Full source commit SHA.
5. Deployment target/repository and workflow run URL or Pages configuration.
6. Build result and date.
7. Manual test result, device, and tester; mark untested items explicitly.

A source branch is not a published Preview. A URL is not proof of which source is deployed. A successful build is not proof of device testing. A user-tested Preview remains part of project history even if its browser tab/session is later lost.

## Safety boundary

- Preview only. Do not merge to Production, change the live site, or trigger a Production deploy without the project owner's separate explicit approval.
- Never conflate the published standard MAP NAVI website-style interface with the suspended Apple-style Full Bottom Panel experiment.
- Never treat `basana/turret-tales-experimental-preview` as the current Apple-style Preview: its URL was switched back to the ordinary interface on 26 Nov.
- Never use `full-panel-preview/` as the Apple-style test URL without a fresh source-to-deployment verification.

## F. Digital Wine Tourism Navigator — Rhine & Mosel

- **Verified at:** 2026-12-08T11:46:50+01:00 (Europe/Berlin).
- **Status:** Public Preview verified.
- **Preview:** https://basana.github.io/map-navi-project-map/wine-tourism-preview/
- **Repository and branch:** `basana/map-navi-project-map` · `feature/wine-tourism-presentation`
- **Presentation source commit:** https://github.com/basana/map-navi-project-map/commit/cf97d1f0292935cef4380132ec67dcefb5c814b8
- **Original artwork source:** `basana/turret-tales-christmas` @ `a1ffe60c6b515a744df64415fc3389c73cc206f3`.
- **Deployment:** Project Map main @ bc80b4b98baf5a6d182869127ad5dc23d8e3d94c · https://github.com/basana/map-navi-project-map/actions/runs/48043058005
- **Testing:** Chrome on Mac at 1440 px, iPhone 13 emulation at 390 px and compact 320 px. Both photo galleries passed button and keyboard checks, and touch swipes passed at the emulated iPhone size. All image elements and both font files loaded. Four navigator links returned HTTP 200. Physical iPhone and Safari checks remain open.
- **Next:** Project lead review.

- **Content update (2026-12-08T13:06:11+01:00):** Added “A distinctive approach to travel” and “Personal experiences beyond physical travel”. Live private video tours are presented as a planned paid service. Source branch: `feature/wine-tourism-author-statement`. Source commit: https://github.com/basana/map-navi-project-map/commit/65dbb68bcb05eb550045725b8e0409200ac4e64e.

## G. Unified regional navigation — Mosel & Winningen

- **Date:** 2026-12-08T13:22:34+01:00 (Europe/Berlin).
- **Preview pages:** [Mosel](https://basana.github.io/map-navi-project-map/unified-navigation-preview/mosel.html#mapPanel), [Winningen Light](https://basana.github.io/map-navi-project-map/unified-navigation-preview/walks.html), [Winningen Dark](https://basana.github.io/map-navi-project-map/unified-navigation-preview/walks-prospekt.html).
- **Repository and branch:** `basana/map-navi-project-map` · `feature/unified-regional-navigation`. [Preview commit](https://github.com/basana/map-navi-project-map/commit/1aa51ebc74c61510075cd2af7b33cd53a413becd).
- **Source:** Published STANDARD NAVI from `basana/turret-tales-preview@595f8df38df4e36db2f61e3002aed0528803b0ad`, byte-for-byte match. Regional source and artwork from `basana/turret-tales-christmas@a1ffe60c6b515a744df64415fc3389c73cc206f3`.
- **Deployment:** Existing Project Map GitHub Pages workflow on `main`.
- **Tests:** Mac Chrome at 1440 px and iPhone 13 emulation at 390 px. Tested real map tiles, route layers, POI search, focus, Pharmacy/Toilets, Reset, simulated GPS updates, directions and Follow/Free View. Tested both Winningen winery maps. With a distant first fix, the walking route stays visible and the distance rail is below the map.
- **Limits:** Physical iPhone and Safari checks remain open. Winningen route is still a schematic line. OSM tiles require a network connection.
- **Winningen follow-up:** Prevented a late Leaflet zoom callback during tab switching by disabling animated zoom on maps that are recreated. Zoom controls remain available. [Fix commit](https://github.com/basana/map-navi-project-map/commit/c04d6632fed797590859ebd2c21962608d60f67d).
- **GPS permission follow-up:** Added a visible invitation above each regional map. The Enable GPS button triggers the native location request, with guidance if access is blocked. [Source commit](https://github.com/basana/map-navi-project-map/commit/537753d2c694c6fe4a263ae694078f17e869ede3).
- **Regional page follow-up:** Placed the guide introduction and contact information in the final About me tab. A floating To the map button opens navigation directly from the splash and clears the map viewport when the map is visible. [Source commit](https://github.com/basana/map-navi-project-map/commit/8cdd530c719d05fa4c943931b076f40754d73948).
- **Swedish and service-map follow-up (2026-12-08T23:27:45+01:00):** Added Swedish Mosel information, kept the final About me tab visible in the wrapped menu, and enlarged the map shortcut. The service layer uses OSM locations and address-matched Winningen municipal venues. A GPS line indicates the nearest mapped result by straight-line distance, with no opening-hours filter. Mac Chrome and iPhone 13 emulation passed for all three pages with a simulated Rauental fix. [Source commit](https://github.com/basana/map-navi-project-map/commit/be69bbdf1614a4fb1e4c515011f07d958267d5cc).

## SHOP-READY · Original HTML

[Separate preview](https://basana.github.io/map-navi-project-map/shop-ready/postcards/) · [Unmodified source](https://github.com/basana/turret-tales-preview/blob/bc77e8cf13f9a5e416b63396b8df9a15e7aff6f8/postcards/index.html). Standalone comparison copy. Keep delivery terms from the newer feature branch when reviewing any production update. No Netlify deploy.

## Street test 01 · [A6](https://basana.github.io/map-navi-project-map/street-test/)

Проба после отзывов гостей. [Сравнение 1:1](street-test/compare-A4.pdf).

SHOP-READY проверен на 320/390/768/1280 px в WebKit и Chromium. При проверке https://turrettales.de/postcards/ вернул 200. HTML совпадает с 82a1c3569649226e97e5e6e7b7418167ac2bd4a3. Все 38 изображений совпадают с ZIP. [Резервная папка магазина](shop-ready/netlify-postcards-patch-only.zip) содержит только postcards/. Не публиковать как отдельный Netlify Drop.
