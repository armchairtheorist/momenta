# Wounds and Burdens

## Wounds

When a character's Vitality is **reduced to 0 or below**:

- If the character has **no more Wound slots**, they immediately gain the **Defeated** condition.

- Otherwise, they **receive a Wound** and **restore their Vitality** back to maximum.

- If this **fills their last Wound slot**, they gain the **Faltering 1** condition.

Whenever a character receives a Wound, roll against the table:

| 1d6   | Effect                                                       |
| ----- | ------------------------------------------------------------ |
| **1** | Gain the **Impaired *N*** condition, where *N* = number of Wounds the character has (including the one just received) |
| **2** | Gain the **Hindered** condition                              |
| **3** | Gain the **Exhausted** condition                             |
| **4** | Gain the **Slowed** condition                                |
| **5** | Gain the **Shrouded** condition                              |
| **6** | Gain the **Broken** condition                                |

Re-roll any conditions that they currently already have, except **Impaired *N*** which stacks (maximum 3).

Conditions obtained from Wounds are cleared as per the normal rules for that condition (see [Conditions and States](conditions-states.md)).

## Burdens

When a character's Strain **reaches or exceeds Max Strain**:

- If the character has **no more Burden slots**, they immediately gain the **Lost** condition.

- Otherwise, they **receive a Burden** and **clear their Strain** back to 0.

- If this **fills their last Burden slot**, they gain the **Unraveling 1** condition.

Whenever a character receives a Burden, the character also will suffer from an **Affliction** condition. Roll against the table:

| 1d6   | Affliction       | Effect                                                       |
| ----- | ---------------- | ------------------------------------------------------------ |
| **1** | **Paranoid**     | You cannot voluntarily end your turn adjacent to an ally.    |
| **2** | **Reckless**     | You cannot use **Brace**, or any **reactive defenses**, or take the **Shift** maneuver. The GM may also adjudicate that other reactions or maneuvers be included as well. |
| **3** | **Obsessed**     | The GM names a fixation on the battlefield (either a combatant, an object, or a place). Each turn, your first maneuver must either move you closer to, or attack, the fixation, if possible. |
| **4** | **Terrified**    | You cannot voluntarily move toward any combatant that has damaged you this combat; if you begin your turn adjacent to one, your first maneuver must be to move away, if possible. |
| **5** | **Withdrawn**    | You cannot attack a combatant unless it has damaged you or an ally this combat. |
| **6** | **Bloodthirsty** | Each turn, your first attack must target the nearest combatant to you, regardless whether it's an ally or enemy. |

Re-roll any Afflictions that they already possess.

Afflictions are only removed when Burdens are healed. Whenever a Burden is removed, the character chooses one of their Afflictions to remove.

## Excessive Damage

Excess damage and Strain is applied again after a character receives a Wound or Burden. It is possible for a single huge attack to cause multiple Wounds or Burdens at once, if the excess damage and Strain is large enough to cause a second Wound or Burden.

> [!TIP]
>
> Mira has a Max Vitality of 21, and suffers a massive attack with 30 damage. She receives 1 Wound, and he has 12 Vitality left over after the attack (21 minus excess damage of 9).
>
> Mira has a Max Strain of 5, and she suffers a mental attack that causes her to gain 11 Strain in one shot. She takes two Burdens (and roll for two Afflictions), and she still has 1 Strain left over.

## Defeat and Loss

- When a character becomes **Defeated**:
  - Their **Vitality is set to 0**.
  - They are **out of the combat scene** and no longer take any turns unless their Defeated condition is removed.
- When a character becomes **Lost**:
  - Their **Strain resets to 0**.
  - Lost characters are still in the combat scene, but **lose some player agency** and must follow GM's commands until the Lost condition is removed.

## Healing

Wounds and Burdens persist after combat scenes. They can be healed during interludes and downtime (see [Interludes](interludes.md) and [Downtime](downtime.md)), or with special abilities during combat.
