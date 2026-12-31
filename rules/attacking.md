# Attacking

To make a **Basic Attack**, or any other maneuver that is an attack:

1. Determine the attack dice pool size, based on the **attribute** used for the attack, and applying any **modifiers** as required.
   - **For weapons**, the attribute used is either POW or AGI, depending on the weapon.
   - **For other attacks**, other attributes may be used.
2. Count the number of hits. If the attack is opposed by a reactive defense (e.g., Dodge), the defender will roll, and their number of hits will be deducted from the attacker's number of hits (minimum 0).
3. Determine the damage from the attack stat block based on the resulting number of hits. For example, a weapon may have the following stat block:

```
[WEAPON] Mace (Crushing, Melee 1)
Weight Class: Medium
Attribute: POW

Effect:
- 0s: 2 damage
- 1s: 7 damage
- 2s: 13 damage
- 3+: 20 damage
```

4. Apply the damage to the defender's **Guard** first, and only after it is depleted, then the remaining damage gets deducted from the defender's **Vitality**.

Some attacks may force the target to take **Strain**, instead of damage. In which case, all of the rules above still apply, but Guard will not defend against Strain (since the defender is not taking physical damage).

## Melee vs. Ranged Attacks

Attack tags determine whether an attack is melee or ranged.

**Melee attacks** are tagged with **Melee N**, with N indicating the reach of the weapon in squares. An attacker can attack any target within the stated reach as long as the attack can reasonably reach the target (GM adjudicates). **Melee attacks are not affected by cover**.

**Ranged attacks** are tagged with **Range N**. N is the **maximum range** of the attack in squares. An attacker can attack any target within the maximum range, as long as they have an unobstructed line-of-sight to the target (see **Line of Sight**). **Ranged attacks are affected by cover**.

For ranged attacks, there could be a penalty modifier to the attack roll depending on how far the target is:

| How far is the target...                   | Attack roll penalty |
| ------------------------------------------ | ------------------- |
| Adjacent to the attacker (1 square)        | -1d penalty         |
| Number of squares up to the attacker's SEN | none                |
| Up to maximum range                        | -1d penalty         |
| Anything over maximum range                | cannot target       |

> If the attacker's SEN is greater or equal to the maximum range, then any attack within maximum range will have no penalty.

If an attack has no **Melee N** or **Range N** tag specified, then by default assume it is **Melee 1**.

## Area Attacks

Any attack that affects an area (including spells) automatically gains the **Imprecise** and **Seeking** tags.

In addition, any creatures that are within the area of effect are affected, even if they are **Hidden**. An area attack affects the space, not a chosen target.

## Improvised Weapons

If the combat scene requires the character to use an improvised weapon, the GM will choose an existing weapon as a template that best matches the nature of the improvised weapon. Improvised weapons behave exactly like the chosen weapon template, but it deals **half damage** (minimum 1).

A character can at most be using/holding one improvised weapon at a time (doesn't take up gear slots).

Superheavy weapons cannot be used as templates for improvised weapons.
