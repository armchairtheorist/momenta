# Targeting

## Line of Sight

Attacks require line of sight to their target. A character has line of sight to a target if they can trace an unobstructed straight line from any part of their space to any part of the target's space. If there are obstructions in between the attacker and the target:

- **Solid obstructions** such as walls and closed doors completely block line of sight.
- **Partial obstructions** like low walls, furniture, fences, and other characters **do not block line of sight**, but may **grant cover**.


## Cover

A character has cover from an attacker if they are behind something that shields part of their body. The GM adjudicates whether something on the battlefield can act as cover.

- A character with cover **cannot have their Mass targeted by a ranged attack**, and the attacker can only attempt an Edge or Mark attack (with the corresponding targeting penalties (see [Hit Locations](hit-locations.md)).
- If a character with cover has **no valid Edge or Mark hit location** (e.g., a creature that is all Mass), it **cannot be targeted by a ranged attack** from that angle.

- **Melee attacks** and any attacks with the **Pervasive** tag ignore cover.

## Visibility

A target's visibility to an attacker also affects how they can be targeted. There are three visibility states.

| Visibility State | Description | Modifier |
|---|---|---|
| Visible | Target can be clearly seen and observed by the attacker. | none |
| Obscured | Location of the target is known by the attacker, but imprecise. | -2d penalty |
| Hidden | Location of the target is unknown by the attacker. | cannot target |

A character can become hidden if they take the **Hide** maneuver.

```
[MANEUVER] Hide
Vigor: 1

You can attempt to hide from targets that you are obscured from or have cover from. Roll an AGI action roll. With 1+ hits, you become hidden to the affected targets. If you fail to hide (0 hits), you can repeat the Hide maneuver again, spending 1 Vigor for every try.
```

Attack rolls made by a hidden attacker gain **+2d bonus** against a target that the attacker is hidden from. After the attack, the character is no longer hidden, and they will need to take the Hide maneuver if they want to attempt becoming hidden again.

Hidden characters may voluntarily show themselves to the target they are hiding from at any time. Hidden characters that are no longer obscured from the target or have cover from the target also become visible automatically.

## Environmental Lighting

| Environmental Lighting | Effect |
|---|---|
| Bright Light | A character perceives all targets as visible. |
| Dim Light | A character perceives targets up to SEN spaces as visible, and beyond that are obscured. |
| Darkness | A character perceives targets that are adjacent to the character (1 space) as obscured, and beyond that as hidden. |

Ancestry archetypes may grant special vision abilities to mitigate poor environmental lighting:

- **Low-Light Vision** - Treat **Dim Light** as **Bright light**, and **Darkness** as **Dim Light** for visibility purposes.
- **Darkvision** - Treat both **Dim Light** and **Darkness** as **Bright Light** for visibility purposes.

## Invisibility

Special abilities may grant the Invisibility condition.

```
[CONDITION] Invisible
Stackable: no
Clear Type: persistent

You are hidden to all other characters in the scene. Characters that can locating invisible creatures will treat you as obscured instead. You will remain hidden even after you attack.
```
