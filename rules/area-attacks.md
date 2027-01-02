# Area Attacks

An area attack is an attack that targets **multiple targets** within a fixed area. Area attacks are handled differently from normal melee and ranged attacks:

- Area attacks have an **area attack tag** that specifies its **area of effect**. All characters that are within the area of effect (including both allies and enemies, unless otherwise specified) are considered targets of the attack.
  - Attacks using the **Blast *N*** and **Wall *N*** tags must also have an accompanying **Range *N*** tag.
  - All area attacks automatically have the **Imprecise** and **Pervasive** tags.
- Area attacks **cannot target hit locations (Imprecise)**, and they are **not affected by cover (Pervasive)**. However, area attacks don't spread through solid obstructions like walls, unless the attack specifies otherwise (GM adjudicates edge cases).
- A **single attack roll** is used for all targets. Resolving the attack (defense rolls, applying damage, etc.) is handled separately per individual target, but the attacker only needs to make a single attack roll.
- **Blast *N*** and **Wall *N*** area attacks require line of sight to an **origin**. Area attacks ignore the distance penalties for ranged attacks, but the origin must still be within Range.
- Area attacks are **not affected by visibility**. Hidden and obscured characters that are within the area of effect are still affected by the attack.

> [!TIP]
>
> Mira throws **Alchemist's Fire (Fire, Range 5, Blast 1)** towards a group of two goblins. Both Goblin A and Goblin B are within the blast area of the attack.
>
> Mira rolls **3 hits** for the attack.
>
> Goblin A attempts to Dodge the attack and gets **2 hits on the defense roll**. As a result, he takes **4 Fire damage** from the **1 remaining hit**.
>
> Goblin B has the Hindered condition, so he **cannot Dodge**. As a result, he takes **12 Fire damage** from the **full 3 hits**, as well as the **Wracked 1 (Fire)** condition.

## Area Attack Tags

| Tag           | Area of Effect                                               |
| ------------- | ------------------------------------------------------------ |
| Blast *N*     | Every space within *N* spaces of an origin. The origin must be within Range and line of sight. |
| Emanation *N* | Every space within *N* spaces of the attacker, excluding the attacker's own space. |
| Cone *N*      | A cone *N* spaces long, starting adjacent to the attacker and widening to *N* spaces at the end. |
| Line *N*      | A straight line *N* spaces long and 1 spaces wide, starting adjacent to the attacker. |
| Wall *N*      | A chain of up to *N* connected spaces, with at least one of the spaces (origin) within Range and line of sight. |