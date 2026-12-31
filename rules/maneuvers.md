# Maneuvers

Characters can perform the following maneuvers. Archetypes and masteries may grant additional maneuvers as well.

| Maneuver          | Vigor    | Limit     | Description                                                  |
| ----------------- | -------- | --------- | ------------------------------------------------------------ |
| Move              | Free / 2 | -         | The character moves a number of squares up to SPD.           |
| Shift             | 2        | -         | The character moves a number of squares up to half SPD (minimum 1) without triggering reactive attacks. |
| Basic Attack      | 2        | -         | Make one attack with an equipped weapon.                     |
| Feint             | 2        | -         | Make one attack with a **Melee weapon** to bestow the **Vulnerable** condition on the target. |
| Shove             | 2        | -         | Make one attack with the **Unarmed Attack** weapon to push the target away. |
| Grab              | 2        | -         | Make one attack with the **Unarmed Attack** weapon to attempt to grab and hold on to the target. |
| Shake It Off      | 2        | -         | Clear one stack of the **Exhausted**, **Grabbed**, **Hindered**, or **Vulnerable** conditions. |
| Catch Your Breath | Free     | Full-turn | Spend 1 Resolve to restore Vitality equal to half Max Vitality. |
| Steady Yourself   | Free     | Full-turn | Clear Strain equal to half Max Strain.                       |
| Surge             | Free     | 1/turn    | Burn mental and spiritual reserves by taking on Strain to increase Vigor. |
| Hide              | 1        | -         | Become hidden from a target if the conditions for hiding are met. |
| Use Consumable    | 1        | -         | Spend a consumable point to activate the effects of one consumable. |
| Cast a Spell      | Variable | -         | Cast a spell.                                                |
| Limit Break       | Free     | Full-turn | Perform a Limit Break.                                       |
| Free Action       | Free     | -         | Perform a quick or minor action.                             |
| Narrative Action  | 1        | -         | You make a narrative roll (as determined by the GM).         |

Maneuvers with a limit of **full-turn** uses up the character's entire turn. The character cannot take any additional maneuvers or reactions that cost Vigor until the start of their next turn, nor can they take any other full-turn maneuvers this turn. Free maneuvers and free Move can still be taken, since they do not cost Vigor.

## Movement Maneuvers

```
[MANEUVER] Move
Vigor: Free / 2

Move a number of spaces up to your SPD. This movement cannot be broken up and has to be resolved all at once. The first Move maneuver each turn is free, and costs no Vigor.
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
- **Swim** - All characters are assumed to be able to swim. When taking the Move maneuver while swimming, treat each space as **difficult terrain**. While swimming, characters **cannot Shift**. If the water is violent, or if the character is carrying heavy load, the GM may first request the character to make a POW narrative roll (of at least Tricky difficulty), and on a "Failure" outcome they **cannot advance that turn**.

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

Make an attack with a Melee weapon. Instead of dealing damage, the target gets the Vulnerable N condition, where N = the number of hits (maximum 3).
```

```
[MANEUVER] Shove
Vigor: 2

Make an attack with the Unarmed Attack weapon. Instead of dealing damage, push the target up to N number of spaces away in a straight line, where N = number of hits (maximum 3). This is considered forced movement.
```

### Grabbing

```
[MANEUVER] Grab
Vigor: 2

Make an attack with the **Unarmed Attack** weapon. Instead of dealing damage, the target gets the Grabbed N condition, where N = number of hits (maximum 3).
```

While the **Grabbed** condition is active, the target is considered grabbed by the attacker.

While grabbed, both the attacker and the target **cannot Move or Shift**. However, if one of the characters is at least two steps bigger than the other based on SIZE, then the bigger character can move freely, and the smaller character will be dragged along to remain in the same relative position as the bigger character (GM adjudication for edge cases). Being dragged in this manner is considered **forced movement**.

The Grabbed condition ends when any of the following happens:

- When all stacks of the Grabbed condition are cleared (through roll-to-clear).
- If forced movement causes the distance between the attacker and target to increase.
- The attacker chooses to **release the grab** at any time as a free maneuver.
- The attacker **becomes Defeated**.

During the attacker's turn, they can reinforce the grab by taking the Grab maneuver again to attempt to add on more stacks of the Grabbed condition (maximum 3).

## Special Maneuvers

```
[MANEUVER] Shake It Off
Vigor: 2

Clear one stack of the Exhausted, Grabbed, Hindered, or Vulnerable conditions.
```

```
[MANEUVER] Catch Your Breath
Vigor: Free
Limit: Full-turn

Spend 1 Resolve to restore Vitality equal to half Max Vitality.
```

```
[MANEUVER] Steady Yourself
Vigor: Free
Limit: Full-turn

Clear Strain equal to half Max Strain.
```

```
[MANEUVER] Surge
Vigor: Free
Limit: 1/turn

You can choose to increase Vigor up to a maximum value of MIND. For each point of Vigor gained in this manner, take 2 Strain. Surge cannot raise Vigor above the Max Vigor, and can only be used once per turn. Characters with MIND 0 cannot Surge.
```

### Hiding

```
[MANEUVER] Hide
Vigor: 1

You can attempt to hide from any enemies that you are obscured from or have cover from. Roll an AGI action roll. With 1+ hit, you become hidden to the affected enemies. If you fail to be hidden, you can repeat the Hide maneuver again, spending 1 Vigor for every try.
```

Attack rolls made by a hidden attacker gain **+2d bonus** against a target that the attacker is hidden from. After the attack, the character is no longer hidden, although if conditions to hide are still in place (they are obscured or have cover), they can immediately take the **Hide** maneuver again to attempt becoming hidden again.

Hidden characters may voluntarily show themselves to the target they are hiding from at any time. Hidden character that lose obscurement or are no longer behind cover, also become no longer hidden.

### Using Consumables

```
[MANEUVER] Use Consumable
Vigor: 1

Spend a consumable point to activate the effects of one consumable.
```

Most consumables have effects that automatically activate upon spending the consumable point. Every consumable will specify **valid targets** for the consumable's effect. Some consumables can be **used for attacking**, in which case the character has to make an attack roll.

### Spellcasting

```
[MANEUVER] Cast a Spell
Vigor: Variable

Cast a spell.
```

The Vigor cost for every spell will vary depending on the make-up, complexity, and scope of the spell (see [Spellcasting](spellcasting.md)).

### Limit Breaks

```
[MANEUVER] Limit Break
Vigor: Free
Limit: Full-turn

Perform a Limit Break.
```

To perform a Limit Break, the character needs to either **spend Momentum**, or **be in Crisis** (see [Limit Breaks](limit-breaks.md)).

### Free Action

```
[MANEUVER] Free Action
Vigor: Free

Perform a quick or minor action.
```

Free actions are maneuvers that can be freely taken without any Vigor cost. Free actions can either be taken during the character's turn, or during another character's turn. Opening a door, picking up a key from a table, shouting to an ally - these can all be considered free actions within reason (GM adjudicates).

### Narrative Actions

```
[MANEUVER] Narrative Action
Vigor: 1

You make a narrative roll (as determined by the GM).
```

Anytime that a GM requires the character to make an ad hoc narrative roll during a combat scene (e.g., for climbing and swimming), the character is taking the Narrative Action maneuver, and needs to spend 2 Vigor. If the character does not have enough Vigor, then the narrative roll results in 0 hits automatically. This outcome cannot be improved using Momentous Feat (or Momentous Fortune, if the GM requires a luck roll).
