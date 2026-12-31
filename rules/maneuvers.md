# Maneuvers

Characters can perform the following maneuvers. Archetypes and masteries may grant additional maneuvers as well.

| Maneuver          | Vigor    | Description                                                  |
| ----------------- | -------- | ------------------------------------------------------------ |
| Move              | Free / 2 | Move a number of spaces up to SPD.                           |
| Shift             | 2        | Move a number of spaces up to half SPD (minimum 1) without triggering reactive attacks. |
| Basic Attack      | 2        | Make one attack with an equipped weapon.                     |
| Feint             | 2        | Make one attack with a **melee weapon** to bestow the **Vulnerable** condition on the target. |
| Shove             | 2        | Make one attack with the **Unarmed Attack** weapon to push the target away. |
| Grab              | 2        | Make one attack with the **Unarmed Attack** weapon to attempt to grab and hold on to the target. |
| Shake It Off      | 2        | Clear one stack of the **Exhausted**, **Grabbed**, **Hindered**, or **Vulnerable** conditions. |
| Catch Your Breath | Free     | **Full-turn**. Spend 1 Resolve to restore Vitality equal to half Max Vitality. |
| Steady Yourself   | Free     | **Full-turn**. Clear Strain equal to half Max Strain.        |
| Surge             | Free     | **1/turn**. Burn mental and spiritual reserves by taking on Strain to increase Vigor. |
| Use Consumable    | 1        | Spend a consumable point to activate the effects of one consumable. |
| Narrative Action  | 1        | Make a narrative roll (as required by the GM).               |
| Hide              | 1        | Become hidden from a target (see [Vision and Lighting](vision-and-lighting.md)). |
| Cast a Spell      | Variable | Cast a spell (see [Spellcasting](spellcasting.md)).          |
| Limit Break       | Free     | **Full-turn**. Perform a Limit Break (see [Limit Breaks](limit-breaks.md)). |

Maneuvers with a limit of **full-turn** uses up the character's entire turn, and can only be taken if the character has not spent Vigor this turn. The character cannot take any additional maneuvers or reactions that cost Vigor until the start of their next turn. Free maneuvers and free Move can still be taken, since they do not cost Vigor.

## Movement Maneuvers

```
[MANEUVER] Move
Vigor: Free / 2

Move a number of spaces up to SPD. This movement cannot be broken up and has to be resolved all at once. The first Move maneuver each turn is free, and costs no Vigor.
```

```
[MANEUVER] Shift
Vigor: 2

Move a number of spaces up to half SPD (minimum 1). This movement cannot be broken up and has to be resolved all at once. Does not trigger reactive attacks.
```

Additional rules for movement:

- If the game is played on a **square map**, diagonal movement costs 1 space, just like horizontal movement. For **hex maps**, every hex costs 1 space.
- Some spaces may be considered **difficult terrain**, in which case it costs double to move into that space. If a character only has 1 space of movement left, they cannot move into difficult terrain.
- Characters with the **Hindered** condition have their **SPD reduced by half (minimum 1)**, and they **cannot Shift**.
- Involuntary movement (like that caused by the **Shove** maneuver) is called **forced movement**, and does not trigger **Forestall** reactions. Forced movement can, however, trigger **Intercept** reactions (shoving an enemy into an ally's reach is a legitimate setup play).

### Climbing and Swimming

- **Climbing** - All characters are assumed to be able to climb. When taking the Move maneuver while climbing, treat every space as **difficult terrain**. While climbing, characters **cannot Shift**. If the climbing surface is particularly treacherous, the GM may first request the character to make a POW or AGI narrative roll (of at least Tricky difficulty), and on a "Failure" outcome they **cannot advance that turn**. On a "Catastrophic Failure" outcome, **they fall**.
- **Swimming** - All characters are assumed to be able to swim. When taking the Move maneuver while swimming, treat each space as **difficult terrain**. While swimming, characters **cannot Shift**. If the water is violent, or if the character is carrying a heavy load, the GM may first request the character to make a POW narrative roll (of at least Tricky difficulty), and on a "Failure" outcome they **cannot advance that turn**.

### Falling

A character that falls takes **2 Crushing damage per space of distance fallen**.

The character's AGI is subtracted from the fallen distance before calculating damage.

> [!TIP]
>
> Mira falls 5 spaces and she has AGI 2. She treats the fall distance as if it is only 3 spaces, and thus she takes 6 Crushing damage from the fall.

### Jumping

- **Long Jump** - When a character takes the Move maneuver, they can traverse obstacles (like empty space, pits, or hazards) that are **no longer than one space** during their movement, as long as they finish their Move on a flat and stable surface.
- **High Jump** - A character can take the Move maneuver to jump straight up. They can jump up to **1 + (POW / 2) spaces vertically**. As part of their vertical jump, they can also move **1 space horizontally in any direction**.

## Attack Maneuvers

```
[MANEUVER] Basic Attack
Vigor: 2

Make an attack with an equipped weapon.
```

```
[MANEUVER] Feint
Vigor: 2

Make an attack with a melee weapon. Instead of dealing damage, the target gets the Vulnerable N condition, where N = the number of hits (maximum 3).
```

```
[MANEUVER] Shove
Vigor: 2

Make an attack with the Unarmed Attack weapon. Instead of dealing damage, push the target up to N spaces away in a straight line, where N = number of hits (maximum 3). This is considered forced movement.
```

### Grab

```
[MANEUVER] Grab
Vigor: 2

Make an attack with the Unarmed Attack weapon. Instead of dealing damage, the target gets the Grabbed N condition, where N = number of hits (maximum 3).
```

While the **Grabbed** condition is active, the target is considered grabbed by the attacker.

During the attacker's turn, they can reinforce the grab by taking the Grab maneuver again to attempt to add on more stacks of the Grabbed condition (maximum 3).

## Special Maneuvers

```
[MANEUVER] Shake It Off
Vigor: 2

Clear one stack of the Exhausted, Grabbed, Hindered, or Vulnerable conditions.
```

```
[MANEUVER] Catch Your Breath (Full-turn)
Vigor: Free

Spend 1 Resolve to restore Vitality equal to half Max Vitality.
```

```
[MANEUVER] Steady Yourself (Full-turn)
Vigor: Free

Clear Strain equal to half Max Strain.
```

```
[MANEUVER] Surge (1/turn)
Vigor: Free

Gain up to MIND Vigor. For each point of Vigor gained in this manner, take 2 Strain. Surge cannot raise Vigor above the Max Vigor, and characters with MIND 0 cannot Surge.
```

### Use Consumable

```
[MANEUVER] Use Consumable
Vigor: 1

Spend a consumable point to activate the effects of one consumable.
```

Most consumables have effects that automatically activate upon spending the consumable point. Every consumable will specify **valid targets** for the consumable's effect. Some consumables can be **used for attacking**, in which case the character has to make an attack roll.

### Narrative Action

```
[MANEUVER] Narrative Action
Vigor: 1

Make a narrative roll (as required by the GM).
```

Anytime that a GM requires the character to make an ad hoc narrative roll during a combat scene (e.g., for climbing and swimming), the character is taking the Narrative Action maneuver, and needs to spend 1 Vigor. If the character does not have enough Vigor, then the narrative roll results in 0 hits automatically. This outcome cannot be improved using Momentous Feat (or Momentous Fortune, if the GM asks for a luck roll).

## Free Actions

Free actions can be freely taken without any Vigor cost, and can either be taken during the character's turn, or during another character's turn. Opening a door, picking up a key from a table, shouting to an ally - these can all be considered free actions within reason (GM adjudicates).
