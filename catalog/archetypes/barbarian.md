# Barbarian

| Prerequisites | Mastery Domains    |
| ------------- | ------------------ |
| POW 2         | Martial, Barbarian |

> **RANK 1**
>
> - **Bonuses:** +2 Max Vitality
> - **Abilities:**
>   - **Martial Training** - You may equip **Medium**, **Heavy**, and **Superheavy** weapons, and **Martial** armor.
>   - **Enter Frenzy** - You have access to the **Enter Frenzy** maneuver to gain the **Frenzy** condition. Your maximum number of Frenzy stacks cannot exceed 1 (this limit can be increased with the **Berserk** mastery).

```
[MANEUVER] Enter Frenzy (Vigor 1, 1/turn)

Effect: Gain 1 stack of the Frenzy condition.
```

```
[CONDITION] Frenzy
Stackable: yes (max 3)
Clear Type: Persistent

Effect: The character is in a state of mounting battle-rage. While Frenzied...
- You gain +1d bonus per stack on all melee weapon attacks. This also applies to reactive attacks.
- You gain a +1 to your SPD.
- You cannot Brace, or use any reactive defenses.
- At the end of your turn, you take Strain equal to your current number of Frenzy stacks.

The Frenzy condition is cleared when you take the Steady Yourself maneuver.
```

> **RANK 2**
>
> - **Bonuses:** +2 Max Vitality
> - **Abilities:**
>   - **Relentless** - Your melee weapon attacks deal +2 damage for every stack of Frenzy.
>   - **Adrenaline** - While Frenzied, you can perform the **Surge** maneuver using BODY instead of MIND. All other rules for Surge remain the same, including taking 2 Strain for each point of Vigor gained. A character with BODY 0 cannot Surge using Adrenaline.

> **RANK 3**
>
> - **Bonuses:** +2 Max Vitality
> - **Abilities:**
>   - **Indomitable** - While Frenzied, you can choose to auto-clear one stack of the **Exhausted**, **Hindered**, or **Slowed** conditions at the end of your turn, instead of rolling to clear.
>   - **Dauntless Frenzy** -  You cannot gain the **Frightened** condition while Frenzied.

## Barbarian Masteries

| Domain    | Mastery             | Type | Slots | Effect                                                       |
| --------- | ------------------- | ---- | ----- | ------------------------------------------------------------ |
| Barbarian | Battle Trance       | SOUL | 1     | While **Frenzied**, when you would take a **Wound**, you may take a **Burden** instead. |
| Barbarian | Berserk             | SOUL | 1     | Your maximum **Frenzy** stacks increase to **3** (from the default 1). |
| Barbarian | Blood Scent         | SOUL | 1     | Creatures with 1+ stacks of **Wracked (Bleeding)** within SEN squares of you cannot be **Hidden** from you — treat them as **Obscured** at maximum, regardless of lighting, cover, or stealth. |
| Barbarian | Bloodfeast          | BODY | 1     | When you defeat a creature with a melee attack while Frenzied, regain **1 Vigor** (up to your cap) and gain **+5 Guard**. This can result in Over-Guard. |
| Barbarian | Bloody Armor        | SOUL | 1     | At the start of your turn, gain an extra **+1 Guard** for every stack of **Wracked (Bleeding)** on yourself, after your Guard refreshes. This can result in Over-Guard. |
| Barbarian | Charging Frenzy     | BODY | 1     | When the Enter Frenzy maneuver takes you from 0 to 1 Frenzy stack, you may immediately take the **Move** maneuver at no Vigor cost. This is in addition to the free Move maneuver you get every turn. |
| Barbarian | Taunt               | SOUL | 1     | Gain the **Taunt** maneuver (Vigor 2):<br />Target one creature within 10 squares that you can reasonably communicate with (GM adjudicates; shared language is not required). Creatures with the Mindless tag cannot be taunted. Make a **POW action roll opposed by the target's INS**. On 1+ net successes, the target gains the **Provoked** condition with you as its source. |
| Barbarian | Terrifying Presence | SOUL | 1     | When you use the Enter Frenzy maneuver, make a **PRE action roll opposed by the target's INS** for each enemy within 5 squares. Each enemy you beat with 1+ net successes gains the **Frightened** condition, with you as the source. |
| Barbarian | Wild Swing          | BODY | 1     | Gain the **Wild Swing** maneuver (Vigor 5):<br />Make a melee attack against **every creature within your melee weapon's range — enemy and ally alike**. Each attack uses the same weapon and rolls its own pool at **-1d**. Allies may use reactive defenses against these attacks as normal. |
