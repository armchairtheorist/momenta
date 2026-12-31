# Targeting

## Line of Sight

Some attacks and abilities require **line of sight** to their target: every **ranged attack**, every spell delivered beyond Touch, and any ability that says so. You have line of sight to a target if you can trace an unobstructed straight line from any part of your square to any part of the target's square.

- **Solid obstacles** — walls, closed doors, terrain the GM rules as impassable to sight — **block line of sight**. A target you cannot trace a clear line to cannot be targeted.
- **Partial obstructions** — low walls, furniture, other creatures — **do not block line of sight**, but may grant **Cover** (see below).
- Line of sight is about geometry, not eyesight. Darkness, Hidden, and Invisible are governed by the Vision rules; you may have line of sight to a target you cannot see.
- The **Pervasive** tag ignores Cover, not line of sight.

## Cover

Cover is a relationship between attacker and target; the target is behind something that shields part of their body. **A creature with cover cannot have their Mass targeted by a ranged attack** (the attacker can only attempt an Edge or Mark attack).

If the target offers no valid Edge or Mark (e.g., a creature that is all Mass), it simply cannot be targeted by a ranged attack from that angle.

Melee attacks ignore cover entirely.

## Visibility

| Visibility | Description | Attack roll penalty |
|---|---|---|
| Visible | Target can be clearly seen and observed. | none |
| Obscured | Location of the target is known, but imprecise. | -2d penalty |
| Hidden | Location of the target is unknown. | cannot target |

## Environmental Lighting

| Environmental Lighting | Effect |
|---|---|
| Bright Light | All combatants are considered visible |
| Dim Light | Combatants up to the character's SEN range are visible; obscured beyond that |
| Darkness | Combatants adjacent to the character are obscured; hidden beyond that |

Certain ancestry archetypes may grant special vision abilities to mitigate poor environmental lighting:

- **Low-Light Vision** - Characters with Low-Light Vision can treat **Dim Light** as **Bright light**, and **Darkness** as **Dim Light** for vision and targeting purposes.
- **Darkvision** - Characters with Darkvision can treat both **Dim Light** and **Darkness** as **Bright Light** for vision and targeting purposes.

## Invisibility

Certain abilities may grant the Invisibility condition.

```
[CONDITION] Invisible
Stackable: no
Clear Type: persistent

Effect: You are always hidden to all other combatants. Combatants that are capable of locating invisible creatures will treat you as obscured instead.
```

## Hiding

```
[MANEUVER] Hide
Vigor: 1

You can attempt to hide from any enemies that you are obscured from or have cover from. Roll an AGI action roll. With 1+ hits, you become hidden to the affected enemies. If you fail to be hidden, you can repeat the Hide maneuver again, spending 1 Vigor for every try.
```

Attack rolls made by a hidden attacker gain **+2d bonus** against a target that the attacker is hidden from. After the attack, the character is no longer hidden, although if conditions to hide are still in place (they are obscured or have cover), they can immediately take the **Hide** maneuver again to attempt becoming hidden again.

Hidden characters may voluntarily show themselves to the target they are hiding from at any time. Hidden characters that lose obscurement or are no longer behind cover, also become no longer hidden.
