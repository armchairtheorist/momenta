# Dice Patterns and Flourishes

Besides counting successes when rolling, **dice patterns** that emerge from the set of rolled values may also trigger special outcomes called **flourishes**. There are three universal dice patterns:

- **Double** - two dice showing the same value.
- **Triple** - three dice showing the same value.
- **Quadruple (Quad for short)** - four dice showing the same value.

Some special abilities may also define their own special dice patterns.

Each d6 in the dice pool may only be **allocated** to a single pattern. This includes all dice in the dice pool, including spark dice. 

> [!TIP]
>
> A 5d6 roll shows the following values: `2`, `3`, `5`, `5`, `5`
>
> - You can pick out one double (`5`, `5`)
> - Or a triple (`5`, `5`, `5`)
> - But you cannot pick out both the double and the triple, as that will require allocating two of the `5` to more than one pattern.
>

Flourishes can be applied multiple times to a single action roll, as long as there are enough allocated dice patterns.

> [!TIP]
>
> A 5d6 roll of `1`, `1`, `4`, `5`, `5` will result in two doubles, and a flourish mapped to a double pattern can be applied twice, if allowed.

Allocation of rolled dice values to patterns is always optional.

Dice patterns and flourishes do not apply to dice pools with 0 dice.

> [!NOTE]
>
> Here are the reference probabilities for different dice patterns to trigger based on dice pool sizes, factoring in spark dice:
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

## Success Requirement

By default, a flourish can only be applied if the action roll itself has at least **1 effective success**.

Some flourishes may specify a higher number of effective successes required for the flourish to apply.

If the success requirement is not met, the flourish will not apply.

## Basic Flourishes

All characters have the following basic flourishes available by default.

```
[FLOURISH] Critical Hit
Scope: Attack rolls
Pattern: Triple
Requirement: 1 effective success

Gain 1 additional success.
```

```
[FLOURISH] Great Success
Scope: Action rolls during narrative scenes
Pattern: Double
Requirement: 1 effective success

If the result of the action roll is "Success", then it is upgraded into "Success with a Bonus". If the result of the roll is "Success at a Cost", then it is upgraded into "Success".
```

```
[FLOURISH] Effortless
Scope: Action rolls during narrative scenes
Pattern: Triple
Requirement: 2 effective success

If the result of the action roll is "Success" or better, recover 1 Resolve.
```

```
[FLOURISH] Momentous
Scope: Action rolls
Pattern: Triple
Requirement: 3 effective successes

Gain 1 Momentum.
```

Other flourishes may be acquired through archetypes, masteries, and other special abilities.
