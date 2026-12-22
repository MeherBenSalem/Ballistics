![Remnants: Ballistics](https://raw.githubusercontent.com/MeherBenSalem/Ballistics/main/marketing/images/banner.png)

**[Docs](https://nightbeam.dev/docs/remnants-ballistics) · [Discord](https://discord.gg/TJc3CxR4jK) · [Source and issues](https://github.com/MeherBenSalem/Ballistics)**

## Firearms built for multiplayer

**Remnants: Ballistics** adds **sixteen hand-built firearms** to Minecraft, from a service pistol to a capacitor-driven railgun. The ballistics engine is **server-authoritative**: your client predicts every shot so firing feels instant, and the server re-checks ammunition, timing, spread and hits with lag-compensated hitboxes before anything is decided. Fit attachments at a **Gunsmith Workbench**, press your own ammunition, and hunt blueprints through vanilla structures.

Runs on **Fabric** and **Forge** for **Minecraft 1.20.1**, and on **Fabric** and **NeoForge** for **Minecraft 1.21.1, 26.2 and 26.3**.

![divider](https://raw.githubusercontent.com/MeherBenSalem/Ballistics/main/marketing/images/divider.png)

![The Arsenal](https://raw.githubusercontent.com/MeherBenSalem/Ballistics/main/marketing/images/header-arsenal.png)

![Sixteen weapons, seven classes](https://raw.githubusercontent.com/MeherBenSalem/Ballistics/main/marketing/images/card-arsenal.png)

| Class | Weapons | Ammunition |
| --- | --- | --- |
| Pistols | R-9 Sidearm, Ironfang .50, Warden .357 (revolver) | 9mm, Magnum |
| SMGs | Viper-9, Spectre PDW | 9mm, 5.7mm |
| Assault rifles | ARX-16, Raven AK, Mantis BR (bullpup) | 5.56mm, 7.62mm |
| Shotguns | Breacher-12 (magazine-fed), Thunderpump (pump) | 12 Gauge |
| Sniper rifles | Ghostline M24 (bolt-action), Longshot .50 (anti-materiel) | .308, .50 BMG |
| LMGs | Titan-56, Bulwark-762 | 5.56mm, 7.62mm |
| Experimental | Voidcaster, Eclipse Railgun | Energy Cell |

- **Fire modes:** every weapon has its own damage, fire rate, magazine, reload times, recoil, spread, falloff, bullet drop, sway, rarity and durability. Modes are semi, burst and full-auto, switched with `V`.
- **Actions:**
  - Tactical reloads keep a round chambered, and empty reloads take longer.
  - The revolver, pump shotgun and bolt-action sniper load one round at a time, and firing interrupts them.
  - Pump and bolt actions are worked between shots.
- **Experimental weapons:** the **Voidcaster** fires void orbs instead of bullets. The **Eclipse Railgun** charges for a second, then fires a rail shot that pierces targets and soft cover.

![Voidcaster and Eclipse Railgun](https://raw.githubusercontent.com/MeherBenSalem/Ballistics/main/marketing/images/card-prototypes.png)

![Shooting](https://raw.githubusercontent.com/MeherBenSalem/Ballistics/main/marketing/images/header-shooting.png)

![Aim down real sights](https://raw.githubusercontent.com/MeherBenSalem/Ballistics/main/marketing/images/card-handling.png)

- **Detailed models:** every weapon has a bevelled voxel model with round barrels, worn edges, engraved names and its own details, from cartridges on the machine gun belts to shells in the shotgun magazine.
- **Sights that work:** aiming lines the weapon's sights up exactly with the centre of the screen. Reflex and holographic sights show their reticle; 4× and 8× scopes switch to a full scope view with zoom-scaled sensitivity.
- **Accuracy:** hip fire is looser than aiming, and moving, jumping and sustained fire widen the spread, while crouching tightens it. Recoil climbs and recovers.
- **Animations:** every weapon has its own equip, idle, inspect, fire and reload animations, with hands that reach that weapon's own magazine, charging handle, pump or bolt.
- **Effects:** muzzle flashes, tracers, smoke, ejected brass and shells, impact particles and sounds for stone, metal, wood, glass, dirt, water and flesh, bullet holes, hit markers, and a far-field echo when a firefight is far away.

![The server scores every shot](https://raw.githubusercontent.com/MeherBenSalem/Ballistics/main/marketing/images/card-ballistics.png)

- **Hits:** hitscan with bullet drop and damage falloff, and **head (×2), body and leg (×0.75)** zones by default.
- **Penetration:** rounds punch through leaves, panes and thin wood, losing damage on the way.
- **Ricochets:** shallow-angle hits can ricochet off hard surfaces.
- **Glass shatters.** Every one of these can be turned off.

![Gunsmithing](https://raw.githubusercontent.com/MeherBenSalem/Ballistics/main/marketing/images/header-gunsmithing.png)

![Build it your way](https://raw.githubusercontent.com/MeherBenSalem/Ballistics/main/marketing/images/card-gunsmith.png)

Put a weapon in the **Gunsmith Workbench** and fill its six slots: optic, muzzle, underbarrel, magazine, stock and finish. A rotating 3D preview and a stat panel show every change before you take the weapon out. Attachments live on the weapon itself, so they show from your own view and in third person, on the ground and in item frames.

![23 attachments, real trade-offs](https://raw.githubusercontent.com/MeherBenSalem/Ballistics/main/marketing/images/card-attachments.png)

- **Optics:** Holo Reflex, Tripoint Holographic, Ranger 4×, Longeye 8×.
- **Muzzle:** Suppressor, Compensator, Muzzle Brake, Flash Hider, Shotgun Choke.
- **Underbarrel:** Vertical, Angled and Stubby grips.
- **Magazines:** Extended, Drum, Quick-Swap.
- **Stocks:** Tactical, Light, Heavy Precision.

Each attachment trades something away. A suppressor is 75% quieter and hides your muzzle flash, but costs 5% damage and some range; a drum doubles your capacity and slows your reload by 35%. Compatibility follows the weapon class, so pistols take no stocks and SMGs take no scopes.

![Five weapon finishes](https://raw.githubusercontent.com/MeherBenSalem/Ballistics/main/marketing/images/card-finishes.png)

![Progression](https://raw.githubusercontent.com/MeherBenSalem/Ballistics/main/marketing/images/header-progression.png)

![From steel to void cores](https://raw.githubusercontent.com/MeherBenSalem/Ballistics/main/marketing/images/card-progression.png)

1. **Materials:** smelt Iron into **Steel**, alloy Copper and Gold into **Brass**, and craft casings, hulls, polymer, **Gun Parts** and **Precision Parts**.
2. **Stations:** build a **Gunsmith Workbench** and an **Ammunition Press**. The press turns casings, propellant and projectiles into all nine ammunition types.
3. **Tiers 1–2** need just materials. **Tier 3** needs an **Advanced Weapon Blueprint**; **tiers 4–5** need a **Prototype Weapon Blueprint**, and the top weapons need **Remnant Alloy** and **Void Cores**. Blueprints come back after crafting and can be copied for friends.
4. **Loot:** weapons, attachments, blueprints and themed finishes turn up in 25 vanilla loot tables, from village weaponsmiths and pillager outposts to bastions, ancient cities and end cities. Armed pillagers, vindicators and piglin brutes drop ammunition when you take them down.

Twelve advancements track the way, from forging steel to a 100-block kill.

![Multiplayer](https://raw.githubusercontent.com/MeherBenSalem/Ballistics/main/marketing/images/header-multiplayer.png)

![Built for servers](https://raw.githubusercontent.com/MeherBenSalem/Ballistics/main/marketing/images/card-multiplayer.png)

- **Server authority:** the server owns ammunition, fire rate, spread, hits, damage, reloads and block changes. Clients predict their own shots and are corrected when the server disagrees.
- **Lag compensation:** player hitboxes are rewound by the shooter's latency, up to 250 ms by default.
- **Shared spread seed:** the server rolls exactly the spread and pellet pattern you saw.
- **Anti-cheat:** replayed shots are dropped; a jitter-tolerant rate limiter blocks double taps; reported aim is clamped; spread can't be shrunk by a modified client.
- **Duplication-safe:** neither the workbench nor the press can duplicate items.
- **Everyone sees everything:** other players' shots, reloads and aiming are animated and heard by everyone nearby.

![Configuration](https://raw.githubusercontent.com/MeherBenSalem/Ballistics/main/marketing/images/header-config.png)

![Tune every number](https://raw.githubusercontent.com/MeherBenSalem/Ballistics/main/marketing/images/card-config.png)

Three config files, all editable in game from the mod list:

- **Client:** HUD corner, scale and opacity; dynamic crosshair and colour; toggle-aim and aim sensitivity; weapon bob, sway, camera shake, flash brightness, tracers, casings and bullet holes; volumes.
- **Common:** turn weapon, ammunition and attachment recipes on or off; structure loot, mob drops and a loot chance multiplier.
- **Server (synced to clients):**
  - damage, PvP, mob and hit-zone multipliers; knockback; spread, recoil and reload speed;
  - ammunition and durability rules; glass breaking, penetration and ricochet;
  - anti-cheat tolerances and lag compensation;
  - per-weapon damage, fire rate, magazine and reload overrides, or disable a weapon entirely.

![Downloads & Compatibility](https://raw.githubusercontent.com/MeherBenSalem/Ballistics/main/marketing/images/header-compatibility.png)

| Minecraft | Loader | Java | Also install |
| --- | --- | --- | --- |
| 1.20.1 | Forge 47.1+ | 17+ | Nothing |
| 1.20.1 | Fabric Loader 0.20.1+ | 17+ | Fabric API, Forge Config API Port 8.0.3+ |
| 1.21.1 | NeoForge 21.1.268+ | 21+ | Nothing |
| 1.21.1 | Fabric Loader 0.20.1+ | 21+ | Fabric API, Forge Config API Port 21.1.6+ |
| 26.2 | NeoForge 26.2.0.93+ | 25+ | Nothing |
| 26.2 | Fabric Loader 0.20.1+ | 25+ | Fabric API, Forge Config API Port 26.2.1+ |
| 26.3 | NeoForge 26.3.0.99+ | 25+ | Nothing |
| 26.3 | Fabric Loader 0.20.1+ | 25+ | Fabric API, Forge Config API Port 26.3.1+ |

- Download the file for **your Minecraft version and loader**. Its name says both: `remnants_ballistics-<loader>-<minecraft>-<version>.jar`.
- Install Remnants: Ballistics on **both the server and every client**, at the same version and with the same loader.
- [Mod Menu](https://modrinth.com/mod/modmenu) is optional on Fabric and opens the config screen (1.21.1 and 26.x; on 1.20.1 the configs are edited as TOML files).
- Remnants: Ballistics is still in **beta** (0.x). Back up your worlds and report anything odd on GitHub.
- Remnants: Ballistics is a mod. It does not work as a Paper, Spigot or Folia plugin.

![Questions](https://raw.githubusercontent.com/MeherBenSalem/Ballistics/main/marketing/images/header-faq.png)

**Which Minecraft versions and loaders are supported?**
Minecraft 1.20.1 on Fabric and Forge, and Minecraft 1.21.1, 26.2 and 26.3 on Fabric and NeoForge. Other versions and loaders are not supported.

**What are the controls?**
Attack fires, Use aims (hold, or toggle in the config), `R` reloads, `V` switches fire mode and `I` inspects. Hold fire to charge the railgun. Reload, fire mode and inspect can be rebound under Controls.

**Can I play without crafting everything?**
Yes. Every weapon, attachment and ammunition type is in the creative tabs. Server owners can also disable whole recipe groups and rely on loot.

**Do bullets break my builds?**
Glass and panes are all that break, and just when `breakGlass` is on (the default). Non-player shooters respect the `mobGriefing` game rule.

**Will it work with my shader pack?**
It is untested with Iris and Oculus. Muzzle flashes use standard additive rendering, which most packs support.

**How do I repair a weapon?**
Use a Weapon Repair Kit at the Gunsmith Workbench, or Gun Parts in an anvil.

**Where are the docs?**
[Weapons](https://github.com/MeherBenSalem/Ballistics/blob/main/docs/WEAPONS.md) · [Attachments](https://github.com/MeherBenSalem/Ballistics/blob/main/docs/ATTACHMENTS.md) · [Crafting & loot](https://github.com/MeherBenSalem/Ballistics/blob/main/docs/PROGRESSION.md) · [Config](https://github.com/MeherBenSalem/Ballistics/blob/main/docs/CONFIG.md) · [Issues](https://github.com/MeherBenSalem/Ballistics/issues)

![Gallery](https://raw.githubusercontent.com/MeherBenSalem/Ballistics/main/marketing/images/header-gallery.png)

![ARX-16, aiming](https://raw.githubusercontent.com/MeherBenSalem/Ballistics/main/marketing/images/renders/fp-arx_16-ads.jpg)

![ARX-16, hip fire](https://raw.githubusercontent.com/MeherBenSalem/Ballistics/main/marketing/images/renders/fp-arx_16-hip.jpg)

![Raven AK, aiming](https://raw.githubusercontent.com/MeherBenSalem/Ballistics/main/marketing/images/renders/fp-raven_ak-ads.jpg)

![Ghostline M24](https://raw.githubusercontent.com/MeherBenSalem/Ballistics/main/marketing/images/renders/fp-ghostline_m24-hip.jpg)

![Thunderpump](https://raw.githubusercontent.com/MeherBenSalem/Ballistics/main/marketing/images/renders/fp-thunderpump-hip.jpg)

![Spectre PDW, desert finish](https://raw.githubusercontent.com/MeherBenSalem/Ballistics/main/marketing/images/renders/fp-spectre_pdw-hip-desert.jpg)

![Titan-56](https://raw.githubusercontent.com/MeherBenSalem/Ballistics/main/marketing/images/renders/fp-titan_56-hip.jpg)

![Voidcaster](https://raw.githubusercontent.com/MeherBenSalem/Ballistics/main/marketing/images/renders/fp-voidcaster-hip.jpg)

![Eclipse Railgun](https://raw.githubusercontent.com/MeherBenSalem/Ballistics/main/marketing/images/renders/fp-eclipse_railgun-hip.jpg)

---

The images on this page are renders of the mod's own models, textures and GUI art made with the project's offline renderer, not in-game screenshots. Remnants: Ballistics is licensed under Apache-2.0. The Barlow Condensed and Inter fonts used in this artwork are licensed under the SIL Open Font License 1.1. All weapons are fictional designs.

---

### More from NightBeam Studio

- **[Remnants: Ashen Legacy](https://www.curseforge.com/minecraft/modpacks/remnants-ashen-legacy)**: the story-driven soulslike RPG modpack built on NightBeam's mods
- **[Premium server plugins](https://nightbeam.dev/store)**: anti-cheat, ranked PvP, SMP setups and more on BuiltByBit
- **[NightBeam Pro](https://nightbeam.dev/memberships)**: the model library and NightBeam Forge credits, from $5 a month
- **[Discord](https://discord.gg/TJc3CxR4jK)**: support, bug reports, suggestions and early looks
- **[Support NightBeam](https://nightbeam.dev/support)**: help keep every mod free

**Follow:** [YouTube](https://www.youtube.com/@nightbeamstudio) · [Instagram](https://www.instagram.com/nightbeamstudio/) · [X](https://x.com/NightBeamLLC) · [Facebook](https://www.facebook.com/profile.php?id=61574823331471)
