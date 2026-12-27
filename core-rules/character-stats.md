# Character Stats

## Vitality

**Vitality** represents a character's physical health. During combat scenes, attacks cause damage which is deducted from the character's Vitality. If damage reduces a character's Vitality to **0 or below**, the character will receive a **Wound**, and their Vitality is restored back to full. If the character has too many Wounds, they risk becoming **Defeated**.

A character's **Max Vitality** is calculated as **(BODY + 3) × 3**. Their Vitality can never exceed ther Max Vitality.

## Strain

Besides physical damage, a character may also gain mental and spiritual stress called **Strain**. Strain may be caused by powerful enemy attacks, witnessing horror, or even voluntarily taken to power certain abilities. 

A character's **Max Strain** is calculated as **MIND + SOUL + 3**. If a character gains enough Strain to **reach or exceed** their Max Strain, they suffer a **Burden**, and their Strain is cleared. If a character is carrying too many Burdens, they risk becoming **Lost**.

## Wounds and Burdens

Characters have **Wound slots**, which represents the maximum number of Wounds that they can receive. If all of their slots are filled, and they need to take another Wound, they become **Defeated** immediately.

Similarly, characters have **Burden slots**, and if a character needs to gain a Burden when all of their slots are already filled, then they become **Lost** immediately.

All characters start with **3 Wound slots** and **3 Burden slots**.

## Resolve

**Resolve** is a strategic resource that represents a character's innate resilience, focus, and ability to endure. Resolve has many uses, and characters can use Resolve to invoke bonds, recover lost Vitality, clear Wounds, and remove Burdens. Resolve is refreshed during **downtime**.

A character's **Max Resolve** is equal to their **SOUL + 8**. Their Resolve can never exceed their Max Resolve.

## Vigor

**Vigor** represents a character's pool of "action points", that can be spent during combat turns on maneuvers. Some Vigor is refreshed at the beginning of every turn, but it never exceeds the character's **Max Vigor**.

All characters start with Max Vigor **equal to 7**, and as characters rank up, their Max Vigor will increase.

Characters refresh Vigor at the beginning of each turn equal to **3 + (BODY / 2)**.

## Guard

**Guard** is an abstract representation of a character's armor and passive defenses, and it helps absorb damage. Like Vitality, it is a depletable resource. Whenever a character takes Vitality damage, **subtract it from Guard first**. Only after Guard reaches 0, then the remaining damage reduces Vitality.

At the beginning of every turn, if the character's Guard is less than their **Max Guard**, then their Guard is automatically replenished to their Max Guard (i.e. replenished to full).

Most characters start with **Max Guard of 0**, unless an archetype says otherwise. Equipping armor or certain masteries may also increase a character's Max Guard. Max Guard gained from different sources are added together.

Unlike other stats, a character's **Guard may temporarily exceed Max Guard**. When that happens, it is called **Over-Guard**. A character with Over-Guard will not have their Guard replenished to its Max Guard value at the beginning of the turn (since it would not be less than their Max Guard).

## Ancestry Stats - Speed (SPD), Senses (SEN), and SIZE

The character's ancestry archetype determines the following character stats:

**SPD** represents how many spaces (either squares or hexes) a character can travel every time they take the **Move** maneuver. Most ancestries will have values **between 4 to 6**.

> [!NOTE]
>
> Grid-based combat in *Momenta* can be played on either **square** or **hex** maps. For convenience, we will refer to only "spaces" in the rules text when it comes to movement and ranges, but know that it applies to both squares and hexes.

**SEN** represents the effective range in spaces that a character can generally perceive without penalty. Typical values range **between 10-15**.

Lastly, **SIZE** represents how physically big the character is, and most characters will be **some variation of Size 1**. The number in the SIZE stat determines the width, in spaces, of the square area that the character occupies.

| SIZE          | Description | Footprint          | Examples               |
| ------------- | ----------- | ------------------ | ---------------------- |
| 1T (smallest) | Tiny        | 1 space            | Sprites                |
| 1S            | Small       | 1 space            | Halflings, Goblins     |
| 1M            | Medium      | 1 space            | Humans, Elves, Dwarves |
| 1L            | Large       | 1 space            | Minotaurs, Lizardfolk  |
| 2             | Huge        | 2x2 spaces         | Ogres, Centaurs        |
| 3             | Giant       | 3x3 spaces         | Giants                 |
| 4+ (biggest)  | Gargantuan  | 4x4 spaces or more | Dragons                |

## Step 8 - Finishing Touches

Calculate the character’s derived stats, including Max Vitality, Max Strain, Max Resolve, Max Vigor, Max Guard, and so forth.

> [!TIP]
>
> For Mira, here are her final character stats:
>
> | Stat                            | Value | Calculation                                                  |
> | :------------------------------ | :---- | :----------------------------------------------------------- |
> | Max Vitality                    | 21    | (BODY + 3) x 3<br />+1 from Half-Elf R1<br />+1 from Warrior R1<br />+1 from Warrior R2 |
> | Max Strain                      | 5     | MIND + SOUL + 3<br />+1 from Half-Elf R1                     |
> | Wound Slots                     | 3     | Default starting value                                       |
> | Burden Slots                    | 3     | Default starting value                                       |
> | Max Resolve                     | 8     | SOUL + 8                                                     |
> | Max Vigor                       | 7     | Default starting value                                       |
> | Vigor refresh (per turn)        | 4     | 3 + (BODY / 2)                                               |
> | Max Guard                       | 4     | +2 from Chain Shirt<br />+1 from Warrior R1<br />+1 from Warrior R2 |
> | SPD                             | 5     | From Half-Elf ancestry archetype                             |
> | SEN                             | 10    | From Half-Elf ancestry archetype                             |
> | SIZE                            | 1M    | From Half-Elf ancestry archetype                             |
> | Equipment - Gear Slots          | 3     | Default starting value                                       |
> | Equipment - Wondrous Item Slots | 1     | MIND                                                         |
> | Equipment - Consumable Points   | 2     | Default starting value                                       |
> | Max Bonds                       | 3     | SOUL + 3                                                     |

------

That is it! The character creation process is complete, and you can see Mira's [full character sheet](https://momenta-rpg.com/dev/catalog/characters/mira).
