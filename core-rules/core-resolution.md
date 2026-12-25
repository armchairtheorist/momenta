# Core Resolution

> [!IMPORTANT]
>
> *Momenta* only requires **d6 dice** to play. But it's recommended to have a lot of d6 dice, since the core resolution mechanic is based on building and rolling d6 dice pools.

> [!IMPORTANT]
>
> Whenever there is a need for any division or calculation of fractional values, **always round down** by default, unless the rules explicitly mentions otherwise.

The core resolution mechanic in *Momenta* is the **action roll**, which involves building a d6 dice pool based on a chosen **attribute**, and modifying the dice pool with **modifiers** that add or remove dice from the pool.

Roll the pool of d6s, and each die that shows a **5 or 6 is a success**. The number of successes determines the result of the action roll, with higher number of successes generally equating to a better result.

Every action roll will define the outcome based on the number of successes rolled.

## Applying Modifiers

Modifiers adjust the number of dice rolled in the dice pool.

-  **+1d bonus** - add 1 dice to the pool.
-  **-1d penalty** - remove 1 dice from the pool.
-  If a roll is affected by multiple modifiers, add them all together (with bonuses netting out penalties), then roll.

## Rolling with Zero Dice

If a dice pool results in rolling 0 dice or fewer:

- Roll two d6 dice and take the **lowest** die.
- If the **lowest die is a 5 or 6**, it counts as one success.

## Bonus Dice

For every **6 that is rolled**, it counts as a success, and you can roll **one additional d6** as a bonus, which adds to the dice pool. If this bonus die also shows a 6, then you can continue rolling bonus dice.

Bonus dice do not trigger when you are rolling a dice pool with 0 dice.

> [!TIP]
>
> A dice pool of 3d6 yields `2`, `5`, and `6`.
>
> The `6` allows us to roll one bonus die, and we roll another `6`, which means we can roll yet another bonus die (we get a `3`).
>
> In total, we now have 3 successes (2 from the original roll, and 1 more from the bonus die), and our dice pool has effectively increased from 3d6 to 5d6.

> [!NOTE]
>
> Here are the reference probabilities for different dice pool sizes, factoring in bonus dice:
>
> | Pool | 0 success | 1 success | 2 success | 3+ success |
> | ---- | --------- | --------- | --------- | ---------- |
> | 0d6  | 89%       | 11%       | -         | -          |
> | 1d6  | 67%       | 33%       | -         | -          |
> | 2d6  | 44%       | 44%       | 11%       | -          |
> | 3d6  | 30%       | 44%       | 22%       | 4%         |
> | 4d6  | 20%       | 40%       | 30%       | 11%        |
> | 5d6  | 13%       | 33%       | 33%       | 21%        |
> | 6d6  | 9%        | 26%       | 33%       | 32%        |
> | 7d6  | 6%        | 20%       | 31%       | 43%        |
> | 8d6  | 4%        | 16%       | 27%       | 53%        |

## Challenge Rolls

Sometimes, another character will have the opportunity to oppose your action roll with their own action roll. Their action roll is called a **challenge roll**.

To resolve challenge roll:

- Roll the challenge roll first, and count the number of successes.
- Roll the action roll next, and count the number of successes.

- Subtract the challenge roll's successes from the action roll's successes; the result (minimum 0 successes) is considered the action roll's effective number of successes.

## Attack Rolls

**Attack rolls (a.k.a. attacks)** are action rolls made to inflict harm or other undesirable effect on a target.

Usually, the target of the attack can challenge the roll with a defensive measure, usually called a **defense roll**.

## Luck Rolls

**Luck rolls (a.k.a. testing your luck)** are action rolls that use the LUCK attribute. Luck rolls are treated differently from other action rolls:

- Luck rolls **do not apply any modifiers**.
- Special abilities that change the number of sucessess of action rolls (e.g. Momentous Feats) **do not apply to luck rolls**.

- Luck rolls **cannot be challenged**. However, in some cases luck rolls may itself serve as a challenge roll to another action roll.
