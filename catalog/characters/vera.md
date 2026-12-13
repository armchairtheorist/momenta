# Vera — Elf, Battle-Priest

| Concept Line                                                 |
| ------------------------------------------------------------ |
| A lantern of the Dawnfather's faith, sent into the dark to find out why the light dims. |

| Name | Character Rank | Tier of Play | Archetypes                            |
| ---- | -------------- | ------------ | ------------------------------------- |
| Vera | 3              | Novice       | Elf (Rank 1)<br />Channeler (Rank 2) |

| Core   | Attribute | Attribute |
| ------ | --------- | --------- |
| BODY 1 | POW 1     | AGI 0     |
| MIND 3 | REA 0     | INS 3     |
| SOUL 0 | PRE 0     | LUCK 0    |

| SPD  | SEN  | SIZE |
| ---- | ---- | ---- |
| 6    | 15   | 1M   |

| Max Vitality | Wound Slots | Max Strain | Burden Slots | Resolve | Max Vigor                     | Max Guard |
| ------------ | ----------- | ---------- | ------------ | ------- | ----------------------------- | --------- |
| 12           | 3           | 8          | 3            | 10     | 7<br />(+4/turn) | 2         |

| Gear Slots | Wondrous Item Slots | Consumable Points |
| ---------- | ------------------- | ----------------- |
| 3          | 3                   | 🔴🔴 (2)            |

| Archetype | Rank | Abilities                                                    |
| --------- | ---- | ------------------------------------------------------------ |
| Elf       | 1    | **Low-Light Vision**                                         |
| Elf       | 1    | **Elven Memories** - Whenever a situation calls for having knowledge about a subject matter, you can spend **1 Strain** to upgrade your knowledge level by one step - from **Unfamiliar to Familiar**, or from **Familiar to Expert**. Only 1 Strain can be spent in this manner for each situation, and it only lasts for the duration of the current situation. |
| Channeler | 1    | **Spellcasting** - You may perform the **Cast a Spell** maneuver, using **INS** as the spellcasting attribute. |
| Channeler | 1    | **Starting Repertoire** - 3 bonus mastery slots (shown below), retrainable during downtime. |
| Channeler | 1    | **Spell Focus** - Casting without a spell focus equipped incurs **-1d** on the spellcasting roll. |
| Channeler | 2    | **Patron's Aura** - An aura of divine protection covering all squares **within 5** of you. Enables the **Helping Hand** reaction. |
| Channeler | 2    | **Patron's Will** - When you cast a spell, you may **bypass the spellcasting roll** and declare successes at **2 Strain per success**. No modifiers of any kind apply. Declare before rolling and before any opposed rolls resolve. |

| Body mastery slots (1) | Mind mastery slots (3)                              | Soul mastery slots (0) | Wildcard slot (1) | Repertoire slots (3)                       |
| ---------------------- | --------------------------------------------------- | ---------------------- | ----------------- | ------------------------------------------ |
| Vigorous               | Rend Art<br />Bolster Art<br />Mending Spirit       | -                      | Beseech           | Lux Resonance (2 slots)<br />Mend Art      |

| Limit Breaks | Effect                                                       |
| ------------ | ------------------------------------------------------------ |
| Undying Vow  | Every ally within SEN squares (including yourself) restores Vitality equal to half their Max Vitality at no Resolve cost, then chooses one of the following:<br/><br/>- Clear Strain equal to half their Max Strain; or<br/>- Clear one condition on themselves that is auto-clear or roll-to-clear. |

| Weapon         | Tags                                        | Dice      | Effect                                               | Notes |
| -------------- | ------------------------------------------- | --------- | ---------------------------------------------------- | ----- |
| Dagger (Light) | Slashing/Piercing<br />Melee 1<br />Range 5 | 1d6 (POW) | 0s: 1 dmg<br/>1s: 4 dmg<br/>2s: 8 dmg<br/>3+: 12 dmg | -     |

| Spell Focus                     | Effect |
| ------------------------------- | ------ |
| Holy Symbol (Basic spell focus) | -      |

| Armor         | Type     | Effect       | Penalty                     |
| ------------- | -------- | ------------ | --------------------------- |
| Armored Cloak | Standard | +2 Max Guard | -1d on all AGI action rolls |

| Spell (2 Vigor to cast) | Roll      | Tags & Defense                                               | Effect                                                       |
| ----------------------- | --------- | ------------------------------------------------------------ | ------------------------------------------------------------ |
| **Lux Rend** (Range 15)   | 3d6 (INS) | Radiant, Indefensible, Imprecise (**blocked by Cover** — no Seeking).<br />**Opposable by PRE.** | 0s: 4 dmg<br />1s: 7 dmg<br />2s: 12 dmg + Shrouded<br />3+: 18 dmg + Shrouded<br />OF: +6 dmg/success |
| **Lux Bolster** (Self, 1 round) | 3d6 (INS) | Buff (cast on an ally at Touch for +1 Vigor).                | Target's weapon attacks gain the **Radiant** tag; target is **immune to Frightened** (existing Frightened cleared). Band-flat: 1s+ grants the full effect. OF: +2 Guard/success. |
| **Lux Mend** (Touch)      | 3d6 (INS) | Restoration — caster chooses **Vitality** or **Strain** ladder. | **Vitality**: 0s: +5 Guard · 1s: recover half Max Vitality · 2s: recover to full · 3+: full **+ clear all stackable auto/roll-clear conditions**. Bands 1+: caster or target spends 1 Resolve. OF: +3 Guard/success.<br />**Strain**: clears 1/2/3/5 Strain by band · 3+ also **clears all non-stackable auto/roll-clear conditions**. OF: +2 Strain cleared/success. |

Spell-shaping (pay extra Vigor when casting): Range +1 step per +1 Vigor (Touch → 15 → 30 → 60) · Area 3×3 (+1 Vigor, -1d) / 5×5 (+2, -2d) / 7×7 (+3, -3d) · Duration +1 round per +1 Vigor.

| Reactive Defenses | Vigor Cost | Dice             | Notes |
| ----------------- | ---------- | ---------------- | ----- |
| Dodge             | 2          | 2d6, take lowest | -     |

| Other Reactions | Vigor Cost              | Trigger                                                      | Notes                                                        |
| --------------- | ----------------------- | ------------------------------------------------------------ | ------------------------------------------------------------ |
| Helping Hand    | The Mend's Vigor cost   | An ally within your Patron's Aura (5 squares) is targeted by an attack. | Cast **Mend** on them; it resolves **before** the attack's damage. Pay range shaping to reach them (Touch base). |
| Brace           | Free                    | When you are about to take damage from an attack.            | Gain resistance to the attack; you become Broken.            |

| Abilities                                                    |
| ------------------------------------------------------------ |
| **Mending Spirit**: When you cast Mend, both you and the target gain **+5 Guard**, regardless of band or ladder. Can result in Over-Guard.<br /><br />**Beseech**: During interlude, restore **1 spent Resolve** (once per interlude).<br /><br />**Patron's Will** economics: your Max Strain is 8 — declaring 3 guaranteed successes costs 6 Strain. Use it when the heal *must* land.<br /><br />**Surge**: once per turn, convert Strain into Vigor at **2 Strain per 1 Vigor**, up to MIND (3) Vigor. |

| Threads (3)                                      | Bonds (3)                                                    |
| ------------------------------------------------ | ------------------------------------------------------------ |
| Novice-raised in the Cloister of First Light.    | [To Mira - Bond 1 / 1 Strand] Half-Elves are curious creatures to me. |
| Walked the pilgrim roads as a lantern-bearer.    | [To Kira - Bond 1 / 1 Strand] Dwarves are curious creatures to me. |
| Chosen as a Voice on the Night of Falling Stars. | [To Maya - Bond 1 / 1 Strand] Humans are curious creatures to me. |

| Playstyle                                                    |
| ------------------------------------------------------------ |
| SEN 15 means your light reaches across the battlefield — but cover blocks it, so keep sightlines. Helping Hand turns incoming blows into healing moments; Mending Spirit armors you both every time. When a Mend absolutely must land at full effect, Patron's Will buys 3 successes for 6 Strain off your deep Elf track. Bolster the frontline against fear before the horrors arrive. |
