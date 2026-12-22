# Asset pipeline

Every asset in the mod is generated from source in [`tools/assets`](../tools/assets): models, textures, icons, animations, sounds, GUIs, particles, translations, recipes, loot and tags. Nothing is hand-edited in `1.21.1/common/src/main/resources` (shared by the Fabric and NeoForge builds), and nothing is copied from Minecraft or other mods. `generate.py` ends by running `port_resources.py`, which mirrors the result into `26.2/` and `26.3/` and rewrites what changed format there (item model definitions, recipe ingredients, advancements, loot conditions and modifiers, renamed vanilla ids, the key-mapping category label, the pack format), and back-ports it to `1.20.1/` (plural data folders, Forge recipe and loot-table-id conditions, recipe results, advancement icons and item predicates, the pre-1.21 common ingot tags, vanilla ids 1.20.1 does not have, the GameTest structure's data version, the pack format); CI re-runs it and fails if the committed 1.20.1 or 26.x files differ.

```
python3 tools/assets/generate.py            # everything (about a minute)
python3 tools/assets/generate.py --no-sound # skip audio synthesis
ELEVENLABS_API_KEY=... python3 tools/assets/sfx_eleven.py  # firearm and handling sounds not yet recorded
python3 tools/assets/check_assets.py --manifest docs/ASSET_MANIFEST.md
python3 tools/docs_gen.py                   # CONFIG/WEAPONS/ATTACHMENTS/PROGRESSION docs
```

Requirements: Python 3.10+, `numpy`, `Pillow`, and `ffmpeg` built with `libvorbis`. Generation is deterministic, except
`sfx_eleven.py`, which calls the ElevenLabs API; `generate.py` keeps the files it recorded (listed in
`sfx_recorded.json`) and never re-synthesises them.

## Sources

| File | Produces |
| --- | --- |
| `voxel.py` | Voxel model description and Java/Blockbench model JSON export; the 2 texels per pixel painter used for blocks and item icons |
| `finish.py` | The weapon and attachment painter, 4 texels per pixel. It works in model space: contact shadows from neighbouring geometry, worn lines on edges that are really exposed, hidden faces left out, overlapping coplanar faces pulled apart so they never flicker, engraved names, shared texels for identical faces, and skins whose patterns run across the whole weapon |
| `kit.py` | Reusable weapon components: bevelled boxes, 8- and 16-sided tubes, crowns, ports, lenses, knobs and pins, picatinny and bottom rails, trigger guards, triggers, raked pistol grips, selectors, flip-up and notch sights, curved magazines, butt pads, sling sockets |
| `guns.py` | The 16 weapons, one function each, plus their presentation data (`gun_visuals`: grip pivot, hip and ADS placement, sight point, muzzle, ejection port, support-hand anchor, attachment mounts, bone pivots, sprint pose, shell type, flash size) |
| `attachments.py` | The 23 attachment models, built around the mount point (8, 8, 8) |
| `items.py`, `blocks.py` | Ammunition, materials and kits; the Gunsmith Workbench and Ammunition Press block models |
| `anims.py` | One Bedrock-format animation set per weapon, built from its family's choreography and its own geometry |
| `sfx.py` | Procedural audio: energy weapons, impacts, UI, blocks and ambience, plus layered fallbacks for every gunshot and handling sound. Encoded as mono Ogg Vorbis |
| `sfx_eleven.py` | Real-recording style gunshots (every firearm, suppressed, distant) and handling foley, generated with ElevenLabs from per-weapon prompts. Takes that are clipped, faint, late or double-hit are rejected; the rest are de-clicked, high-passed, loudness-matched to the sound they replace and recorded in `sfx_recorded.json`. Raw takes are cached in `build/sfx_eleven`. Free-plan output must credit elevenlabs.io (see `NOTICE`) |
| `art.py` | Container GUIs, HUD sprites (scope, reflex dot, holographic reticle), muzzle and energy flash sheets, bullet hole, particles, void orb, mod-list logo |
| `data_gen.py` | Recipes (crafting, smelting, blasting, ammunition press), loot tables and global loot modifiers, tags, damage types, advancements |
| `lang.py` | `en_us.json`, including config-screen keys parsed from the config sources |
| `raster.py` | A small numpy rasteriser used for icons, viewmodel previews and marketing renders |
| `preview_viewmodel.py`, `render_hero.py` | Offline first-person (hip and ADS) previews and three-quarter hero renders used to tune poses and review designs |
| `marketing_renders.py` | Studio, build and first-person renders for the marketing kit (see [marketing/README.md](../marketing/README.md)) |
| `check_assets.py` | Cross-checks the generated set against the Java registries and writes the [asset manifest](ASSET_MANIFEST.md) |

## Model conventions

- Java model pixels: barrel toward −Z (north), +Y up, weapon centred on x = 8, within the −16..32 element range. Rotations are single-axis multiples of 22.5°, as Java item models require.
- Each weapon is split into six part models (`models/gun/<weapon>/{body,action,magazine,stock,sights,muzzle}.json`). Parts a weapon lacks are shipped empty so registration is uniform.
- `tools/assets/blockbench/<weapon>.json` holds the whole weapon as one model with its parts as outliner groups, for editing in Blockbench. Open it as a Java Block/Item model. Edits should be ported back into `guns.py`, which stays the source of truth.

## Adding a weapon

1. Add a `WeaponDefinition` to `Weapons.java`: stats, ammunition, modes, slots, sound profile, rarity, tier.
2. Add a function to `guns.py` with the model and visuals. Use `render_hero.py` and `preview_viewmodel.py` to review the design and tune the hip and ADS poses.
3. Add `TUNING` (and, if it is charged with a handle, `CHARGE_HANDLE`) entries in `anims.py`.
4. Add a crafting recipe in `data_gen.py`, a display name in `lang.py`, and loot entries if wanted.
5. Run `generate.py`, `check_assets.py` and `docs_gen.py`.
