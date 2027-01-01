# Spell Shaping

Every Art has a **basic shape**, its default range, duration, and area when casting the spell at the Art's base Vigor cost. The caster may upgrade any dimension that the Art lists as **Shapeable**, paying additional Vigor per step.

## Range Shaping

| Step     | Range                     |
| -------- | ------------------------- |
| 1        | Self                      |
| 2        | Touch (Melee 1)           |
| 3        | SEN                       |
| 4        | 2x SEN                    |
| 5        | 4x SEN                    |
| Every +1 | Double the previous range |

The range value represents the maximum number of squares that the spell can reach. Most Arts will start with a basic range shape at either step 1 or 2. Every step up adds **+1 to the Vigor cost** of the spell.

A caster may always deliver a spell at any range step **below** its basic shape at no change in Vigor cost. Casting below the basic shape grants no Vigor discount. Touch can mean either the caster or a creature adjacent to the caster.

A spell delivered at **Touch** is a **melee attack** and carries the **Melee 1** tag: it behaves exactly like any other Melee 1 attack. It is not affected by cover, takes no point-blank penalty, and may be impacted by Reactive Attacks and Reactive Defenses. A spell delivered at any range beyond Touch is considered a **ranged attack** and carries the **Range N** tag, where N is the delivered range.

## Duration Shaping

| Step     | Duration                |
| -------- | ----------------------- |
| 1        | 1 round / instantaneous |
| 2        | 2 rounds                |
| Every +1 | +1 round                |

At the beginning of a caster's **first turn each round**, the duration values of all their spells are reduced by 1. If that reduces the duration to **0 rounds**, then the **spell is ended**.

Most Arts will start with a basic duration shape at step 1. Every step up adds **+1 to the Vigor cost** of the spell. If the caster wishes to sustain a spell for a prolonged duration, it's easier to do so with the **Sustained Casting** mastery that allows extending an active spell's duration and paying the Vigor cost incrementally round-by-round, rather than committing all of the Vigor spend at casting time.

Note that a caster can always elect to end a spell early as a free action on their turn, even if there is still duration remaining.

## Area Shaping

| Step | Area                                                         | Roll Penalty |
| ---- | ------------------------------------------------------------ | ------------ |
| 1    | Single target                                                | none         |
| 2    | Area 1 (3x3 squares, or one square in every direction from the center) | -1d penalty  |
| 3    | Area 2 (5x5 squares)                                         | -2d penalty  |
| 4    | Area 3 (7x7 squares)                                         | -3d penalty  |

Most Arts will start with a basic area shape at step 1. Every step up adds **+1 to the Vigor cost** of the spell. Unlike range and duration shaping, area shaping is capped at step 4. As the area gets bigger, the attack roll gets increasing penalties as well.

When an Art is cast as an Area spell, the **attack is rolled separately for each target** within the area, against each target's defenses individually. **Every target in the effective area is affected by the spell**, regardless whether it's friend or foe. Area spell attacks automatically gain the **Imprecise** and **Pervasive** tags.

How area shaping interacts with range shaping:

- If the **Range** is either **Self** or **Touch**, then the area is represented as an **emanation** that radiates outward from the caster (the caster is considered the center, and is not impacted by the spell effect).

- If the **Range is greater than 1**, then the area is represented as a **blast** with a center chosen by the caster that is within range. The caster must have line of sight to the chosen center square.

## Special Area Shapes

Instead of area shaping emanations and blasts as described above, spellcasters with certain masteries can instead deploy a few special area shapes:

| Area Shape | Vigor Cost | Roll Penalty | Description                                                  |
| ---------- | ---------- | ------------ | ------------------------------------------------------------ |
| Salvo N    | +N         | none         | Only applies if the Range of the spell is at least Touch, and the basic area shape is at step 1 (single target). You can target up to N additional targets within Range. |
| Cone N     | +N         | -1d penalty  | Only applies if the Range of the spell is at least Touch. Draw a triangle with the apex adjacent to the caster, that is N squares deep and N squares wide at the base, with the cone pointing in a chosen direction. |
| Wall N     | +N         | -1d penalty  | Only applies if the Range of the spell is at least 2 squares. Draw a chain of up to 2 x N connected squares, each adjacent to the previous one (the chain may bend). The wall is 1 square wide, and at least one of its squares must be within Range. |
| Line       | +2         | -1d penalty  | Only applies if the Range of the spell is at least 2 squares. Draw a straight line originating from the caster that is 2 squares wide and extends a number of squares in a chosen direction up to the Range of the spell. |