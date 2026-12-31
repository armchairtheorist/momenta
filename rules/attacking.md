# Attacking

To make an attack roll:

1. Determine the attack dice pool size, based on the **attribute** used for the attack, and applying any **modifiers** as required.
   - **For weapons**, the attribute used is either POW or AGI, depending on the weapon.
   - **For other attacks**, other attributes may be used.
2. Roll the attack roll and count the number of hits. If the attack is opposed by a reactive defense (e.g., Dodge), the defender will roll, and their number of hits will be deducted from the attacker's number of hits (minimum 0).
3. Determine the damage from the attack or weapon stat block based on the resulting number of hits.

> [!TIP]
>
> ```
> [WEAPON] Longsword
> Tags: Slashing, Piercing, Melee 1, Deflect
> Weight Class: Medium
> Attribute: POW
> Damage: 5H + 2
> ```
>
> A longsword that scores 3 hits will inflict 17 damage.

4. Apply the damage to the defender's **Guard** first, and only after it is depleted, then the remaining damage gets deducted from the defender's **Vitality**.

> [!IMPORTANT]
>
> Some attacks may force the target to take **Strain**, in addition to, or instead of damage. Guard does not defend against Strain.

## Melee vs. Ranged Attacks

Attack tags determine whether an attack is melee or ranged.

- **Melee attacks** are tagged with **Melee *N***, with *N* indicating the **reach** of the weapon in spaces. An attacker can attack any target within reach as long as the attack can reasonably reach the target (GM adjudicates). **Melee attacks are not affected by cover**.

- **Ranged attacks** are tagged with **Range *N***, where *N* is the **Max Range** of the attack in spaces. An attacker can attack any target within Max Range, as long as they have an unobstructed line of sight to the target (see [Line of Sight and Cover](line-of-sight-cover.md)). **Ranged attacks are affected by cover**.

For ranged attacks, an attack roll penalty may apply depending on how far the target is:

| Where is the target?               | Modifier      |
| ---------------------------------- | ------------- |
| Adjacent to the attacker (1 space) | -2d penalty   |
| Between 2 and SEN spaces           | none          |
| Beyond SEN, up to Max Range spaces | -2d penalty   |
| Over Max Range spaces              | cannot target |

> [!IMPORTANT]
>
> If the attacker's SEN is greater or equal to Max Range, then any attack within Max Range will yield no penalty (unless the target is adjacent to the attacker).

If an attack has no **Melee *N*** or **Range *N*** tag, by default assume it is **Melee 1**.

## Area Attacks

Attacks that affect an area (including spells) usually will have the **Imprecise** and **Seeking** tags.

**Hidden** characters that are within the area of effect of an attack are still affected by the attack.

## Improvised Weapons

If the combat scene requires the character to use an improvised weapon, the GM will choose an existing weapon as a template that best matches the nature of the improvised weapon. Improvised weapons behave exactly like the chosen weapon template, but it **deals half damage** (minimum 1).

A character can at most be using/holding one improvised weapon at a time (doesn't take up gear slots).

Superheavy weapons cannot be used as templates for improvised weapons.

## List of Attack Tags

Attack tags describe how **attacks and weapons behave**, as well as their **damage types** (see [Damage](damage.md)).

| Tag          | Description                                                  |
| ------------ | ------------------------------------------------------------ |
| Slashing     | This attack does slashing (i.e., cutting) physical damage.   |
| Piercing     | This attack does piercing (i.e., pointed, impaling) physical damage. |
| Crushing     | This attack does crushing (i.e., bludgeoning, blunt) physical damage. |
| Melee *N*    | This attack can be used to do melee attacks, and has a reach of *N* spaces. |
| Range *N*    | This attack can be used to do ranged attacks, and has a Max Range of *N* spaces. |
| Reflexive    | This attack can be used to perform the **Forestall** reactive attack. |
| Penetrating  | Damage from this attack **bypasses Guard**.                  |
| Indefensible | The attack cannot be opposed by using **reactive defenses**. |
| Imprecise    | The attack **cannot target hit locations** besides Mass.     |
| Seeking      | The attack is **not affected by cover**.                     |
| Deflect      | This weapon can be used to perform the **Deflect** reactive defense. Normal weight class restrictions on the attacking weapon apply. |
| Shield       | This weapon is a shield and can be used to perform the **Deflect** reactive defense. There is no weight class restriction on the attacking weapon. |
| Cumbersome   | Attacking with this weapon costs **3 Vigor** instead of 2. This includes reactive attacks like **Forestall**, **Intercept**, and **Counterattack**. |

> [!IMPORTANT]
>
> - The **Deflect** and **Shield** tags mark weapons that are capable of deflecting attacks. The character will still need access to the **Deflect reaction** in order to use them to deflect attacks.
> - **Imprecise ranged attacks** cannot be used to attack a target behind cover, unless the attack also has the **Seeking** tag (which essentially turns it into a ranged area attack). Imprecise melee attacks are unaffected by cover, since melee attacks are not affected by cover.
> - Other damage types besides Slashing, Piercing, and Crushing can be represented by their own tag (e.g., **Fire**, **Mental**, **Cosmic**, etc.).
