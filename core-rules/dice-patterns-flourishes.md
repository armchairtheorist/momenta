# Dice Patterns and Flourishes

Besides counting successes when rolling, **dice patterns** that emerge from the set of rolled values may also trigger special outcomes called **flourishes**. There are three universal dice patterns:

- **Double** - two dice showing the same value.
- **Triple** - three dice showing the same value.
- **Quadruple (Quad for short)** - four dice showing the same value.

Some special abilities may also define their own special dice patterns.

## Triggering Flourishes

To trigger a flourish, individual die values from the rolled dice pool are **assigned to a dice pattern**. All dice in the dice pool are eligible to be assigned, including spark dice. However, each die in the pool can only be assigned to a single pattern, which triggers a single flourish.

> [!TIP]
>
> Mira rolls an attack, and she has the following flourishes available at her disposal:
>
> - Critical Hit, which triggers on a triple.
> - Venom Strike, which also triggers on a triple.
> - Distracting Strike, which triggers on a double.
>
> If she rolls 5d6 with the following values: `2`, `3`, `5`, `5`, `5`
>
> - She can trigger Distracting Strike using the double (`5`, `5`).
> - Or she can trigger either Critical Hit or Venom Strike using the triple (`5`, `5`, `5`). However, she cannot trigger both, since every assigned pattern can only trigger a single flourish.
> - Similarly, if she chooses to trigger Distracting Strike, she will not be able to trigger either of the other two flourishes. Essentially, she is choosing to use the double and forgo the triple.
>

The same flourish can be applied multiple times to a single action roll, as long as there are enough assigned patterns.

> [!TIP]
>
> A 5d6 roll of `1`, `1`, `4`, `5`, `5` results in two doubles, and a flourish triggered by a double pattern can be applied twice, unless the flourish says otherwise.

Triggering of flourishes is always optional. If multiple flourishes are triggered and the ordering matters, then the player can **choose the order** that the flourishes take effect.

Flourishes do not apply to dice pools with 0 dice.

> [!NOTE]
>
> Here are the reference probabilities for different dice patterns to appear based on dice pool sizes, factoring in spark dice:
>
> | Pool | Double | Triple | Quad |
> | ---- | ------ | ------ | ---- |
> | 0d6  | -      | -      | -    |
> | 1d6  | 3%     | <1%    | <1%  |
> | 2d6  | 26%    | 2%     | <1%  |
> | 3d6  | 58%    | 7%     | 1%   |
> | 4d6  | 85%    | 19%    | 3%   |
> | 5d6  | 97%    | 36%    | 6%   |
> | 6d6  | 100%   | 55%    | 13%  |
> | 7d6  | 100%   | 74%    | 22%  |
> | 8d6  | 100%   | 88%    | 35%  |
>

## Trigger Requirement

By default, a flourish can only be triggered if the action roll itself results in **1+ success**. This is in addition to meeting the dice pattern requirement for triggering the flourish.

Some flourishes may specify a higher number of successes that is required for the flourish to trigger.

Trigger requirements are checked **after resolving opposition rolls**. Successes gained from one flourish count toward the trigger requirements of any flourish triggered after it.

## Basic Flourishes

All characters have the following basic flourishes available by default.

```
[FLOURISH] Critical Hit
Scope: Attack rolls
Trigger: Triple or Quad

Gain 1 additional success on a Triple, and 2 additional successes on a Quad.
```

```
[FLOURISH] Effortless Spell
Scope: Spell rolls
Trigger: Double

Recover 1 Vigor spent on casting the spell. This flourish can only be applied once per spell, and only Vigor spent on casting the spell can be recovered in this manner.
```

```
[FLOURISH] Turning Point
Scope: Action rolls
Trigger: Double, 4+ successes

Gain 1 Momentum.
```

```
[FLOURISH] Great Success
Scope: Narrative rolls
Trigger: Triple, 2+ successes

If the result of the action roll is "Success", then it is upgraded into "Success with a Bonus". If the result of the roll is "Success at a Cost", then it is upgraded into "Success".
```

```
[FLOURISH] Resolute Success
Scope: Narrative rolls
Trigger: Triple, 2+ successes

If the result of the action roll is "Success" or better, recover 1 Resolve.
```

Other flourishes may be acquired through archetypes, masteries, and other special abilities.
