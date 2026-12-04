# ETAVERSE architecture decision: UNIV + WORLD

Status: approved direction, incremental migration. Existing repositories and Pages URLs remain unchanged.

## Ownership
- univ-rpg: existing university hub and shared travel registry during migration.
- univ-rpg-template: university-specific starter and current reference engine.
- world-rpg-template: planned city/neighborhood starter, compatible with the university starter.
- rpg-core: planned shared engine, reusable reconstruction tools and agent skills. Extract tested modules incrementally from existing sources; do not rewrite a working engine.
- yongam-rpg: first city migration pilot. Preserve local map evidence, repository history and public URL.

## Compatibility contract v1
Use stable world id (lowercase ASCII, 2–24 chars) shared by SCHOOL.id, world.json, hub entry and room namespace. Manifest type is campus, neighborhood or city. Coordinates WGS84 [lon,lat]; local meters x east, z south; heights meters. Existing campus.json is the initial interchange format. Retain actual OSM IDs and height provenance in evidence sidecars where necessary.
Keep current KRPG lifecycle hooks and existing server protocol until tested adapters are available. Preserve univ.passport.v1, per-world save namespaces and existing registry URLs. Shared passport across same-origin Pages is not cross-origin authentication. Never transmit private room codes to untrusted worlds.
Pin engine source revision in each downstream repository; record imported modules, license, changes and test results. No automatic overwrites of world-specific code. Breaking changes require migration notes and backward compatibility tests. City flags must be enforced at runtime before release; a manifest alone is not enforcement.

## Migration order
1. Establish repository ownership and explicit reuse licenses. Review existing source and third-party notices.
2. Extract one tested module at a time into rpg-core; retain adapters in both templates.
3. Create city starter from pinned reference, implement city feature gating and map builder, then migrate yongam-rpg in a staging tree.
4. Verify boot, mobile, collisions, actual map/height evidence, travel and multiplayer before main deployment. Register verified worlds in hub.
5. Propagate generic improvements via reviewed, versioned releases; never blindly sync incompatible projects.

## Contribution and safety
Read AGENTS.md and both city and reconstruction skills. Accept code, licensed imagery, public geographic facts and creative ideas via reviewed contributions. Preserve regional identity, bilingual UI, accessibility, safe gameplay, privacy and licensing. No harassment or personal records; no secrets in commits. Preserve KAIST protected graphics ownership. Record blockers and unfinished work in HANDOFF.md.

Current limitation: world-rpg-template and rpg-core are not yet accessible; current GitHub connector cannot create repositories. Existing university template remains the temporary upstream. No runtime migration or deployment is implied by this document.
