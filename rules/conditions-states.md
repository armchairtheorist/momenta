# Conditions and States

A **condition** is a status applied to a character that can later be removed. Every condition is either **stackable** or **non-stackable** and has one of three **ways to clear it**.

## Stacking

A stackable condition is written as **Condition *N***, where *N* is the number of stacks (e.g., **Impaired 3**). Stacks of the same condition are cumulative, up to the max limit.

> [!TIP]
>
> If a character has **Impaired 1** and subsequently receives **Impaired 2**, then the character now has **Impaired 3**.

**All stackable conditions cap at 3 stacks.** The only exception is **Faltering** and **Unraveling**, which are uncapped.

## Clearing Conditions

There are three ways to clear conditions. For clearing purposes, a **non-stackable condition counts as having 1 stack.**

- **Auto** - At the end of the affected character's turn, lose 1 stack of the condition. The condition is fully cleared when the number of stacks reaches 0.

- **Action roll** - At the end of the affected character's turn, make an action roll using the specified attribute, and remove a number of stacks equal to the number of hits. The condition is fully cleared when the number of stacks reaches 0.

- **Persistent** - Does not clear on its own. The condition description will specify how it's cleared. If it doesn't, the condition lasts until the effect that caused it ends.

Conditions may also be cleared via special abilities or maneuvers, like the **Shake It Off** maneuver.

## List of Conditions

Here is the list of general conditions. Special abilities, archetypes, or masteries may also define their own conditions.

| Condition | Stackable | Clears |
|---|---|---|
| Affliction (Affliction Type) | no | persistent |
| Broken | no | auto |
| Cursed | no | persistent |
| Defeated | no | persistent |
| Exhausted | no | action roll (POW) |
| Faltering | yes (unlimited) | persistent |
| Frightened | no | action roll (PRE) |
| Grabbed | yes (max 3) | action roll (POW or AGI) |
| Hindered | no | action roll (POW or AGI) |
| Impaired | yes (max 3) | auto |
| Invisible | no | persistent |
| Lost | no | persistent |
| Provoked | no | auto |
| Shrouded | no | action roll (INS) |
| Slowed | no | action roll (AGI) |
| Surprised | no | auto |
| Unraveling | yes (unlimited) | persistent |
| Vulnerable | yes (max 3) | persistent |
| Wracked (Damage Type) | yes (max 3) | auto |

```
[CONDITION] Affliction (Affliction Type)
Stackable: no
Clears: persistent

You suffer a mental affliction that affects your behavior. Afflictions are usually given by Burdens, and whenever a Burden is removed, you can choose one Affliction to remove. You may not have more than one Affliction of the same type.
```

```
[CONDITION] Broken
Stackable: no
Clears: auto

Your Guard is 0, and you may not take any maneuvers or reactions, except for free actions or the free Move maneuver during your turn.
```

```
[CONDITION] Cursed
Stackable: no
Clears: persistent

When you make a luck roll, it always results in 0 hits.
```

```
[CONDITION] Defeated
Stackable: no
Clears: persistent

You are out of the combat. You no longer take any turns, maneuvers, or reactions. When you receive the Defeated condition, your Vitality is set to 0, and any stacks of the Faltering condition are cleared.

When the Defeated condition is removed, your Vitality is restored to 1, and you may take the Catch Your Breath maneuver immediately, at no Vigor cost.
```

```
[CONDITION] Exhausted
Stackable: no
Clears: action roll (POW)

Refresh only half your Vigor at the beginning of each turn (min 1).
```

```
[CONDITION] Faltering
Stackable: yes (unlimited)
Clears: persistent

At the end of your turn, roll a single 1d6. If you roll above the number of Faltering stacks, you are safe and add 1 Faltering stack. Otherwise, you are at risk of being Defeated. Make a luck roll, and if you get 0 hits, immediately gain the Defeated condition. Otherwise, add 1 Faltering stack.
```

```
[CONDITION] Frightened
Stackable: no
Clears: action roll (PRE)

You cannot voluntarily move toward, or melee attack, the source of the fear (ranged attacks against the source are allowed). The source of the fear is assigned (with GM adjudication) at the moment the Frightened condition is inflicted.
```

```
[CONDITION] Grabbed
Stackable: yes (max 3)
Clears: action roll (POW or AGI)

While grabbed, both the attacker and the target cannot Move or Shift. However, if one of the characters is at least two steps bigger than the other based on SIZE, then the bigger character can move freely, and the smaller character will be dragged along to remain in the same relative position as the bigger character (GM adjudication for edge cases). Being dragged in this manner is considered forced movement.

The Grabbed condition ends when any of the following happens:

- All stacks of the Grabbed condition are cleared through action rolls.
- Forced movement causes the distance between the attacker and target to increase.
- The attacker chooses to release the grab at any time as a free action.
- The attacker becomes Defeated.
```

```
[CONDITION] Hindered
Stackable: no
Clears: action roll (POW or AGI)

Your SPD is halved (min 1). You cannot take the Shift maneuver, or take the Dodge reaction.
```

```
[CONDITION] Impaired
Stackable: yes (max 3)
Clears: auto

You take a -1d penalty per stack on all rolls, including attacks (except luck rolls, which are exempt from modifiers).
```

```
[CONDITION] Invisible
Stackable: no
Clears: persistent

You are hidden to all other characters in the scene. Characters that can locate invisible characters will treat you as obscured instead. You remain hidden even after you attack.
```

``` 
[CONDITION] Lost
Stackable: no
Clears: persistent

You remain on the battlefield, but your will is no longer your own. When you receive the Lost condition, your Strain is reset to 0, and any stacks of the Unraveling condition are cleared. While you are Lost, you cannot gain Strain from any source, including voluntarily.

At the start of your turn, the GM gives you a one-sentence command; you must act toward it, although the choice of tactical execution (e.g., choosing which maneuver to use, and which weapon to attack with, etc.) remains yours. You may attempt to resist the GM's command: make a PRE roll, and if you get 3+ hits, you instead take no maneuvers during that turn. The players can choose when within the round they want a Lost character to take its turn.

If a character already under GM control gains the Lost condition, it gains the Defeated condition instead.
```

```
[CONDITION] Provoked
Stackable: no
Clears: auto

You are fixated on this condition's source (your provoker). You take a -2d penalty on attacks and other hostile action rolls against any target other than your provoker. The penalty applies to area attacks as well, unless your provoker is within the area of effect of the attack. If you gain Provoked from a new source, the newest provocation replaces the old.
```

```
[CONDITION] Shrouded
Stackable: no
Clears: action roll (INS)

Your senses are degraded. Visible targets become obscured to you, and obscured targets become hidden to you.
```

```
[CONDITION] Slowed
Stackable: no
Clears: action roll (AGI)

You may take your turn in a round only after every non-Slowed character has already taken all their turns.
```

```
[CONDITION] Surprised
Stackable: no
Clears: auto

While you have this condition, you also have the Slowed condition, and you cannot take reactions. When the Surprised condition is cleared, the attached Slowed condition is also cleared.
```

```
[CONDITION] Unraveling
Stackable: yes (unlimited)
Clears: persistent

At the end of your turn, roll a single 1d6. If you roll above the number of Unraveling stacks, you are safe and add 1 Unraveling stack. Otherwise, you are at risk of being Lost. Make a luck roll, and if you get 0 hits, immediately gain the Lost condition. Otherwise, add 1 Unraveling stack.
```

```
[CONDITION] Vulnerable
Stackable: yes (max 3)
Clears: persistent

The next attack that targets you gains +1d per stack of the Vulnerable condition. All stacks of the Vulnerable condition are cleared once the attack has been resolved. Area attacks, and attacks that do not make a roll are not affected and do not consume the stacks.
```

```
[CONDITION] Wracked (Damage Type)
Stackable: yes (max 3)
Clears: auto

The Wracked condition is assigned a damage type. At the end of your turn, take 2 damage per stack of the specified damage type. This damage is considered Penetrating (bypasses Guard), and all damage is taken before the stack is reduced by 1 each turn. Resistance and Weakness apply to Wracked damage.
```

## States

States are different from conditions, and are not arbitrarily applied or removed. If a character meets the definition of a state, they are considered to be in that state, and if they no longer meet the definition, they are considered to be out of the state.

```
[STATE] Crisis

A character is in Crisis if any of the following is true:
- They have the Faltering condition
- They have the Unraveling condition
- They have no more empty Wound slots
- They have no more empty Burden slots
```

```
[STATE] Stressed

A character is Stressed if their Strain is equal to or more than half of their Max Strain.
```
