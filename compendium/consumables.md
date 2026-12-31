# Consumables

Consumables are **single-use items** that can be used for healing, buffing, de-buffing, or even attacking. It is assumed that adventurers are generally well prepared and always in possession of a good mix of consumables for most situations. In *CrossCut*, we do not track individual consumables, but instead use **consumable points**.

To use a consumable, a character will mark off a consumable point, and they can apply the effect of any of the consumables that are on the common consumables compendium. It is assumed that adventurers will have access to all of the common consumables.



## Common Consumables

```
[CONSUMABLE] Restoration Balm
Target: Self, Adjacent Ally

Effect: The target spends 1 Resolve and restores Vitality equal to half their maximum Vitality.
```

```
[CONSUMABLE] Energy Drink
Target: Self, Adjacent Ally

Effect: Restore the target's Vigor by 3.
```

```
[CONSUMABLE] Alchemist's Fire (Fire, Range 5, Pervasive, Imprecise)
Weight Class: Light
Attribute: AGI

Effect:
- 0s: 1 damage
- 1s: 4 damage
- 2s: 8 damage, target gains Wracked 1 (Fire)
- 3+: 12 damage, target gains Wracked 1 (Fire)
```

```
[CONSUMABLE] Smoke Bomb
Target: Self

Effect: Target becomes Obscured from all enemies until the start of their next turn.
```



## Exotic Consumables

```
[CONSUMABLE] Phoenix Ember
Target: Adjacent Ally

Effect: Remove the target's Defeated condition.
```

```
[CONSUMABLE] Lightning in a Bottle (Shock, Range 5, Pervasive, Imprecise)
Weight Class: Light
Attribute: AGI

Effect:
- 0s: 1 damage
- 1s: 4 damage, target gains Wracked 1 (Shock)
- 2s: 8 damage, target gains Wracked 2 (Shock)
- 3+: 12 damage, target gains Wracked 3 (Shock)
```
