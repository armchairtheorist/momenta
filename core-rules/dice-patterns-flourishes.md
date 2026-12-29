# Dice Patterns and Flourishes

Besides counting successes when rolling, **dice patterns** that emerge from the set of rolled values may also trigger special outcomes called **flourishes**. There are three universal dice patterns:

- **Double** - two dice showing the same value.
- **Triple** - three dice showing the same value.
- **Quadruple (Quad for short)** - four dice showing the same value.

Special abilities may also define their own unique dice patterns.

## Triggering Flourishes

To trigger a flourish, individual die values from the dice pool are **assigned to a dice pattern**. All dice in the pool are eligible to be assigned, including spark dice. Each die in the pool can only be assigned to a single pattern, which triggers a single flourish.

> [!TIP]
>
> Mira, our example has these flourishes at her disposal:
>
> - Critical Hit, which triggers on a Triple.
> - Venom Strike, which also triggers on a Triple.
> - Distracting Strike, which triggers on a Double.
>
> Mira makes a 5d6 attack roll which yields: `2`, `3`, `5`, `5`, `5`.
>
> - She can trigger Distracting Strike using the Double (`5`, `5`).
> - Or she can trigger either Critical Hit or Venom Strike using the Triple (`5`, `5`, `5`). But she can't trigger both, since every assigned pattern can only trigger a single flourish, and there is only one Triple.
> - If she chooses to trigger Distracting Strike instead, she can't trigger either of the other two, since she is choosing the Double over the Triple.
>

The same flourish can be applied multiple times to a single action roll, as long as there are enough assigned patterns, and the flourish doesn't forbid it.

> [!TIP]
>
> 5d6 dice pool yields: `1`, `1`, `4`, `5`, `5`.
>
> There are two Doubles, and a flourish triggered by a Double can be applied twice here, unless the flourish description says otherwise.

Triggering flourishes is optional. If multiple flourishes trigger on a single roll, and the sequence of the flourishes triggering matters, then the player can **choose the order** that the flourishes take effect. Flourishes do not apply to dice pools with 0 dice or fewer.

> [!NOTE]
>
> Reference probabilities for different dice patterns based on dice pool sizes, factoring in spark dice:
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

## Trigger Requirements

A flourish can only be triggered if the action roll itself results in **1+ success**. Some flourishes may specify a higher number of successes required for triggering.

Trigger requirements are checked **after resolving opposition rolls**, so a strong opposition roll may prevent even a large dice pool from triggering any flourishes.

If a flourish adds successes to the action roll (e.g., Critical Hit), the successes gained **count toward trigger requirements** of any flourish triggered after it.

## Basic Flourishes

All characters have the following basic flourishes available. Other flourishes can be acquired through archetypes, masteries, and other special abilities.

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
