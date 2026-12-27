# Core Resolution

The core resolution mechanic in *Momenta* is the **action roll**, which involves building a d6 dice pool based on a chosen **attribute**, and modifying the dice pool with **modifiers** that add or remove dice from the pool.

Roll the pool of d6s, and each die that shows a **5 or 6 is a success**. The number of successes determines the result of the action roll, with a higher number of successes generally equating to a better result.

> [!IMPORTANT]
>
> *Momenta* only requires **d6 dice** to play. But it's recommended to have a lot of d6s, since the core resolution mechanic is based on building and rolling d6 dice pools. Ten d6s per player should be a comfortable amount.

> [!IMPORTANT]
>
> Whenever there is a need for any division or calculation of fractional values, **always round down** by default, unless the rules explicitly mention otherwise.

## Applying Modifiers

Modifiers adjust the number of dice rolled in the dice pool.

-  **+*N*d bonus** - add *N* dice to the pool.
-  **-*N*d penalty** - remove *N* dice from the pool.
-  If a roll is affected by multiple modifiers, add them all together (with bonuses netting out penalties), then roll.

## Rolling with Zero Dice

If a dice pool results in rolling 0 dice or fewer:

- Roll two d6 dice and take the **lowest** die.
- If the **lowest die is a 5 or 6**, it counts as one success.

## Spark Dice

Every 6 you roll counts as a success, and it also "sparks" - **roll one additional d6**, called a **spark die**, and add it to the dice pool. A spark die that shows a 6 will spark again, so a lucky roll can keep going.

Spark dice apply to every action roll, but do not trigger if your action roll has a dice pool with 0 dice.

> [!TIP]
>
> A dice pool of 3d6 yields `2`, `5`, and `6`.
>
> The `6` allows us to roll one spark die, and we roll another `6`, which means we can roll yet another spark die (we get a `3`).
>
> In total, we now have 3 successes (2 from the original roll, and 1 more from the spark dice), and our dice pool has effectively increased from 3d6 to 5d6.

## Opposition Rolls

Sometimes, another character will have the opportunity to oppose your action roll with their own action roll. Their action roll is called an **opposition roll**.

To resolve an opposition roll:

- Roll the opposition roll first, and count the number of successes.
- Roll the action roll next, and count the number of successes.
- Subtract the opposition roll's successes from the action roll's successes (minimum 0 successes).

A strong opposition roll can effectively negate an action roll by zeroing out all of its successes.

## Types of Action Rolls

### Attack Rolls

**Attack rolls (a.k.a. attacks)** are action rolls made during combat scenes to inflict harm or other undesirable effects on a target.

The target of the attack can usually oppose the roll with a defensive measure, which is called a **defense roll**.

### Spell Rolls

**Spell rolls** are action rolls made during combat scenes to cast a spell. Spell rolls that inflict harm or other undesirable effects on a target are also considered attack rolls.

The target of a spell attack can usually oppose the roll with a defense roll.

### Narrative Rolls

Narrative rolls are action rolls made to resolve narrative actions, and yield one of the five narrative action results (Success with a Bonus, Success, Success at a Cost, Failure, Catastrophic Failure).

Most action rolls made during narrative scenes will be narrative rolls, and occasionally the GM may require characters to make narrative rolls during combat scenes as well.

### Luck Rolls

**Luck rolls (a.k.a. testing your luck)** are action rolls that use the LUCK attribute. Luck rolls are treated differently from other action rolls:

- Luck rolls **do not apply any modifiers**.
- Special abilities that change the number of successes of action rolls (e.g. Momentous Feats) **do not apply to luck rolls**.
- Luck rolls **cannot be opposed**. However, in some cases a luck roll may itself serve as an opposition roll to another action roll.

## Dice Pool Sizes

Typical dice pool sizes are 2–4 for starting characters, 4–6 for veterans, and 7+ for legends.

> [!NOTE]
>
> Here are the reference probabilities for different dice pool sizes, factoring in spark dice:
>
> | Pool | 0 successes | 1 success | 2 successes | 3 successes | 4+ successes |
>| ---- | ----------- | --------- | ----------- | ----------- | ------------ |
> | 0d6  | 89%         | 11%       | -           | -           | -            |
> | 1d6  | 67%         | 28%       | 5%          | 1%          | <1%          |
> | 2d6  | 44%         | 37%       | 14%         | 4%          | 1%           |
> | 3d6  | 30%         | 37%       | 22%         | 8%          | 3%           |
> | 4d6  | 20%         | 33%       | 26%         | 13%         | 8%           |
> | 5d6  | 13%         | 27%       | 27%         | 18%         | 14%          |
> | 6d6  | 9%          | 22%       | 27%         | 21%         | 22%          |
> | 7d6  | 6%          | 17%       | 24%         | 22%         | 30%          |
> | 8d6  | 4%          | 13%       | 21%         | 22%         | 39%          |
