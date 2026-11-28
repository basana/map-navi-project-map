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

## B. Separate full bottom-panel interaction build — source exists, deployment not confirmed

- **Repository:** https://github.com/basana/turret-tales-preview
- **Branch:** `map-navi-interaction-build-2026-11-25`
- **Recorded branch HEAD:** `65facc6fa1f5150deb174d4fab816e3be4ae8059`
- **Panel module:** https://github.com/basana/turret-tales-preview/blob/map-navi-interaction-build-2026-11-25/map-navi-full-panel.js
- **Panel module blob:** `fb82b7331d408bf88151c90718322b82414a9896`
- Source contains the full-screen map, top category rail, large expandable bottom rail, nested horizontal card track and My Ship / Toilets / Pharmacy interactions.
- **Status:** source branch identified; a separate published Pages deployment and its exact URL are not confirmed in the available records. Do not invent a URL or say this panel branch was deployed. Do not substitute the older `turret-tales-experimental-preview` deployment.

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
