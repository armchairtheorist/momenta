# Damage

## Damage Types

Every attack carries one or more **damage type tags**, set by the weapon, spell, or ability. Damage types could determine the kind of defense that could be used to mitigate the attack, or affect **Resistances** and **Weaknesses**.

| Damage Type                  | Description                                                  |
| ---------------------------- | ------------------------------------------------------------ |
| Slashing, Piercing, Crushing | Attacks that deal one of the three flavors of physical damage. If an attack does not have any damage type tags specified, assume that it is **Crushing by default**. |
| Fire                         | Attacks that do damage based on flame and heat.              |
| Earth                        | Attacks that do damage based on stone, rocks, or grounding force. |
| Water                        | Attacks that do damage based on water, ice, or freezing cold. |
| Air                          | Attacks that do damage based on wind, pressure, or vacuum.   |
| Mental                       | Attacks on the mind.                                         |
| Cosmic                       | Attacks that defy worldly physics, like time, fate, void.    |
| Radiant                      | Attacks using holy, light, or positive energy.               |
| Necrotic                     | Attacks using decay, entropy, or dark energy.                |
| Corrosive                    | Attacks that dissolve, poison, or break down matter.         |
| Shock                        | Attacks using electrical charge, voltage, or plasma.         |
| Sonic                        | Attacks that do damage based on sound waves, vibration, or concussive pitch. |
| Untyped                      | Usually represents falling, drowning, or other kinds of environmental damage. Untyped damage is **not affected by Guard, resistances, weaknesses**, and generally cannot be mitigated. |

> A single attack may carry several damage type tags. For example, a **holy flaming axe** may carry the **Slashing**, **Radiant**, and **Fire** tags.
>

## Multiple Damage Types

Some weapons may have their damage type tag listed as **X/Y**. This means that for every attack, the weapon may either be of damage type X or damage type Y, but never both at the same time. The choice is made by the attacker when the attack is being made.

Example: A magical rapier of fire may have its damage type listed as **Slashing/Piercing, Fire**. This means that for every attack, the attacker can decide whether the attack should be a Slashing attack or a Piercing attack. Regardless, the attack will always carry the Fire damage type.

## Resistance and Weakness

Resistances and weaknesses modify the amount of damage that a target may take from an attack:

- If a target has **resistance**, damage is **halved** (minimum 0) before being applied to Vitality.
- If a target has **weakness**, damage is **doubled** before being applied to Vitality.

Resistances and weaknesses are only applied to the portion of the damage that reaches Vitality, and not to the damage that depletes Guard.

Also, **attacks that deal Strain** are **not affected by resistance and weakness**. Therefore, effects that grant resistance/weakness to an attack (Brace, Arcane Shield, the Mark hit location, etc.) do nothing against attacks that deal Strain.

Resistances and weaknesses are typed to specific damage types. Examples: **Resistance (Crushing)**, **Resistance (Fire)**, **Weakness (Radiant)**, and so forth.

> Some abilities like the **Brace** maneuver or targeting the **Mark hit location** say that you "gain resistance/weakness to the attack". This just means that regardless of damage type, the character has resistance or weakness against that attack only. This follows the same rules for stacking and canceling out resistances/weaknesses as per below.

For a creature that has resistance to all three of the physical damage types, you can use the **Resistance (Physical)** shorthand to represent having **Resistance (Slashing)**, **Resistance (Piercing)**, and **Resistance (Crushing)**. Same applies to weaknesses as well.

Special handling of resistances and weaknesses for attacks that carry multiple damage types:

- If an attack has multiple damage types, and the defender has **resistance to at least one listed damage type** and **no weaknesses** to any listed damage type, then the defender has **resistance** against the attack.
- Similarly, If an attack has multiple damage types, and the defender has **weakness to at least one damage type** and **no resistances** to any listed damage type, then the defender has **weakness** against the attack.
- If a defender has **at least one resistance and one weakness** against any of the attack's listed damage types, then the defender treats the attack normally **without any resistances or weaknesses**.

> [!NOTE]
> Cancelling out resistances and weaknesses in this simple manner is a design decision to speed up play.

Example: Kira deals 20 damage with the holy flaming axe (Slashing, Radiant, Fire) to a creature with 5 Guard:

| If the creature has...                    | Then they will take this much Vitality damage... | Notes                   |
| ----------------------------------------- | ------------------------------------------------ | ----------------------- |
| No resistances or weaknesses              | 15 damage = 20 damage - 5 Guard                  |                         |
| Resistance (Fire)                         | 7 damage = (20 damage - 5 Guard) / 2             |                         |
| Resistance (Slashing) + Resistance (Fire) | 7 damage = (20 damage - 5 Guard) / 2             | No stacking resistances |
| Weakness (Fire)                           | 30 damage = (20 damage - 5 Guard) x 2            |                         |
| Weakness (Radiant) + Weakness (Fire)      | 30 damage = (20 damage - 5 Guard) x 2            | No stacking weaknesses  |
| Resistance (Slashing) + Weakness (Fire)   | 15 damage = 20 damage - 5 Guard                  | Cancels out             |
