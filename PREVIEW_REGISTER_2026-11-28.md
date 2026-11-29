# MAP NAVI — Preview Register

**Created:** 2026-11-28  
**Purpose:** Permanent handoff record. This file is the canonical place to recover Preview addresses and distinguish deployed previews from source-only experiments.

## A. Published browser Preview — MAP NAVI / My Ship

- **Preview URL:** https://basana.github.io/turret-tales-preview/
- **Repository:** https://github.com/basana/turret-tales-preview
- **Branch:** `main`
- **Recorded published commit:** `595f8df38df4e36db2f61e3002aed0528803b0ad`
- **Commit page:** https://github.com/basana/turret-tales-preview/commit/595f8df38df4e36db2f61e3002aed0528803b0ad
- **Repository README:** https://github.com/basana/turret-tales-preview/blob/main/README.md
- README explicitly identifies this repository as an isolated GPS Follow / Free View device-test Preview, says it is not Production, and gives the Preview URL above.
- The 26 Nov commit message is “Publish GPS and Münzplatz fixes to Preview”.
- The source HTML includes My Ship / saved-ship functionality, Pharmacy / WC emergency controls, and GPS Follow UI.
- The project owner reports having opened and repeatedly tested the published Preview. Preserve this as user-reported test history; do not erase or downgrade it because a later assistant cannot retrieve the original browser session.
- **Important scope distinction:** this deployed `main` snapshot is the published GPS / My Ship Preview. Its current `index.html` does not contain the separate `.mn-bottom-rail` / `.mn-card-track` full bottom-panel implementation described in section B. Do not claim those two builds are identical.

## B. Original full bottom-panel interaction source branch

- **Repository:** https://github.com/basana/turret-tales-preview
- **Branch:** `map-navi-interaction-build-2026-11-25`
- **Recorded branch HEAD:** `65facc6fa1f5150deb174d4fab816e3be4ae8059`
- **Panel module:** https://github.com/basana/turret-tales-preview/blob/map-navi-interaction-build-2026-11-25/map-navi-full-panel.js
- **Panel module blob:** `fb82b7331d408bf88151c90718322b82414a9896`
- Source contains the full-screen map, top category rail, large expandable bottom rail, nested horizontal card track and My Ship / Toilets / Pharmacy interactions.
- **Status:** this is the original source branch, not the hosted copy. The restored, published copy and its deployment record are in section C. Do not substitute the older `turret-tales-experimental-preview` deployment.

## C. Restored Full Bottom Panel Preview — isolated Project Map Pages deployment

- **Preview URL:** https://basana.github.io/map-navi-project-map/full-panel-preview/
- **Deployment repository:** https://github.com/basana/map-navi-project-map
- **Deployment branch merged:** `restore/full-panel-preview-2026-11-29` → `main`
- **Source repository:** https://github.com/basana/turret-tales-preview
- **Source branch:** `map-navi-interaction-build-2026-11-25`
- **Exact source HEAD:** `65facc6fa1f5150deb174d4fab816e3be4ae8059`
- **Source files:** `index.html`, `map-navi-full-panel.js`, `manifest.json`
- **Restoration changes:** fixed the stale JS URL that pointed to the rejected experimental Preview; moved the module alongside the restored page; gave the restored page its own manifest; repaired both state helpers and drag snap points so compact / quarter / third / half / full are all reachable. The original source CSS already contained quarter and half styling.
- **Production boundary:** only the Project Map repository is changed. No application Production files, Netlify site, or live turrettales.de assets are modified.
- **Live deployment commit:** `9a03f48b2dcb4d39c7a264237b25150da0359ec4` (Project Map repository `main`).
- **GitHub Pages workflow:** [Run #91 — successful, 17 seconds](https://github.com/basana/map-navi-project-map/actions/runs/46292411043) published the restored page; [Run #93 — successful, 18 seconds](https://github.com/basana/map-navi-project-map/actions/runs/46293203952) published the deployment/test record. Run #95 (21 seconds) then repaired the Project Map script.
- **Deployment state:** published and fetched successfully. The page, its JS module and its manifest all return successfully at the Preview URL above.
- **Browser test:** [Desktop browser test run](https://agent.tinyfish.ai/runs/60ecbb6b-8d25-4dfa-979b-d2fc12776866), 29 Nov 2026. Map and markers rendered; bottom rail/handle present; Places / My Ship / Toilets / Pharmacy buttons present; Toilets displayed 12 cards and Pharmacy 10; no JavaScript runtime errors observed; GPS permission was not requested.
- **Manual/device test state:** iPhone/iPad testing is still pending. The desktop browser test is not user approval.
- **Known remaining checks:** Places mode showed its hint but no object cards in the desktop test; investigate why its initial castle-card track was empty. My Ship had no saved berth, so save/show was not tested. Carto tiles showed an `API KEY REQUIRED` watermark; map remained interactive. Verify POI marker focus, drag through all five heights, iPhone portrait, iPad landscape, and smooth map movement while the panel expands. The source currently calls Leaflet `invalidateSize()`; upward map shifting is not yet verified.

## D. Project Map graph rendering repair — 29 Nov 2026

- **Fix commit:** https://github.com/basana/map-navi-project-map/commit/647972544ee02cea440fcdde1cb93004ae89bb27
- **Root cause:** a literal backslash-n sequence had been inserted outside a JavaScript string inside `renderDashboard()`, making the entire Project Map inline script fail to parse. The graph coordinate gap for the `spatial` group was also repaired and the SVG/canvas height extended.
- **Pages workflow:** Run #95 succeeded (21 seconds).
- **Browser verification:** https://agent.tinyfish.ai/runs/99811104-0b16-4081-b31d-e377ac8124ea
- **Result:** Dashboard and graph both render; 31 nodes and 32 connections are visible; both spatial nodes are present and open their details; no JavaScript errors were observed.

## Operating rule — never lose Preview again

For every Preview update, record all of the following in this file and the Project Map:
1. Preview URL (one stable URL where possible).
2. Source repository and branch.
3. Full source commit SHA.
4. Deployment target/repository and workflow run URL or Pages configuration.
5. Build result and date.
6. Manual test result, device, and tester; mark untested items explicitly.
7. Whether this is GPS/My Ship baseline, full-panel interaction build, or another named candidate.

A Preview is not considered recoverably documented until the URL and exact source commit are recorded together. A successful build is not proof of device testing. A user-tested Preview remains part of project history even if its browser tab/session is later lost.

## Safety boundary

- Preview only. Do not merge to Production, change the live site, or trigger a Production deploy without the project owner's separate explicit approval.
- Never conflate the published GPS/My Ship Preview with the separate source-only full-panel branch.
- Do not use `basana/turret-tales-experimental-preview` as the canonical Preview: its recorded deployment showed the old interface and was rejected by the project owner.
