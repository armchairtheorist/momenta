# Reactions

Reactions are maneuvers that can be taken at any time (usually outside of a character's turn), in response to a **trigger**. When a trigger event is met, the character has the option to take the reaction immediately, provided that the Vigor cost is paid. For any single trigger, a character may take at most one reaction.

All characters can perform the following reactions. Archetypes and masteries may grant additional reactions as well.

| Reaction  | Trigger                                      | Vigor | Description                                               |
| --------- | -------------------------------------------- | ----- | --------------------------------------------------------- |
| Dodge     | You are targeted by an attack roll.          | 2     | Oppose the attack with an AGI defense roll.               |
| Brace     | You are about to take damage from an attack. | Free  | Gain **resistance** to the attack, but become **Broken**. |
| Intercept | A character out of reach moves into reach.   | 2     | Attack a character that moves into your reach.            |
| Forestall | A character in your reach tries to move.     | 2     | Attack a character within your reach that tries to move.  |

## Reactive Defenses

```
[REACTION] Dodge
Trigger: You are targeted by an attack roll.
Vigor: 2

Oppose the attack with an AGI defense roll.
```

A reactive defense is a reaction that opposes an attack with a defense roll. Some archetypes grant other reactive defenses, such as the Warrior's **Deflect**.

Every attack roll can only be opposed by **one reactive defense**. If the character has multiple defense options, they will need to choose which one to use for each incoming attack. Defense rolls are opposition rolls, which means they need to be declared and rolled before the attack roll is made.

Attacks with the **Indefensible** tag cannot be opposed by a reactive defense.

## Brace

```
[REACTION] Brace
Trigger: You are about to take damage from an attack.
Vigor: Free

Gain resistance to the attack. After the attack is resolved, immediately gain the Broken condition.
```

> [!NOTE]
>
> Although Brace has no Vigor cost, effectively it can only be used once, since once the character receives the Broken condition, they are locked out of taking any further maneuvers and reactions until the condition is cleared. Players should treat this as a last resort.
>
> Brace is not a defense roll, and thus it may be used after a defense roll has already been attempted. It can also be used against Indefensible attacks.

## Reactive Attacks

```
[REACTION] Intercept
Trigger: A character out of reach of one of your equipped melee weapons moves into reach.
Vigor: 2

Make a Basic Attack against the triggering character using the equipped melee weapon. This interrupts the movement, but the target can finish their movement after the attack resolves.
```

```
[REACTION] Forestall
Trigger: A character within reach of one of your equipped melee weapons with the Reflexive tag attempts to move, and it is not forced movement.
Vigor: 2

Make a Basic Attack against the triggering character using the equipped melee weapon with the Reflexive tag. This interrupts the movement, but the target can finish their movement after the attack resolves.
```

A reactive attack is a reaction that makes an attack. Some archetypes grant other reactive attacks, such as the Warrior's **Counterattack**.
