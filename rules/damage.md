# Damage

## Damage Types

All attacks have one or more damage types. Damage types interact with the target's **Resistance** and **Weakness**, as well as determine the kind of defense that can be used to mitigate the attack.

**Physical Damage Types**

- **Slashing** - Attack does slashing or cutting physical damage.
- **Piercing** - Attack does piercing or impaling physical damage.
- **Crushing** - Attack does crushing, bludgeoning, or blunt physical damage.

**Energy Damage Types**

- **Fire** - Attacks that do damage based on flame and heat.
- **Cold** - Attacks that do damage based on ice and freezing cold.
- **Shock** - Attacks using electrical charge, voltage, or plasma.
- **Corrosive** - Attacks that dissolve, poison, or break down matter.
- **Sonic** - Attacks that do damage based on sound waves, vibration, or concussive pitch.
- **Radiant** - Attacks using holy, light, or positive energy.
- **Necrotic** - Attacks using decay, entropy, or dark energy.

**Other Damage Types**

- **Mental** - Attacks on the mind.
- **Cosmic** - Attacks that defy worldly physics, like time, fate, void.

Damage types are represented on an attack or weapon using **attack tags**.

> [!TIP]
>
> A flaming longsword may have the **Slashing**, **Piercing**, and **Fire** attack tags. This means that an attack from a flaming longsword has the possibility of dealing any of these three damage types.

Treat weapons or attacks with no specified damage type as **Crushing** by default.

## Resistance, Weakness, and Immunity

Resistance and Weakness modify the amount of damage that a target may take from an attack:

- If a target has **Resistance** against an attack, damage is **halved** before applying to Guard and Vitality.
- If a target has **Weakness** against an attack, damage is **doubled** before applying to Guard and Vitality.
- If a target has **Immunity** against an attack, damage is **set to 0** (other effects of the attack still apply).

Resistance and Weakness can either be applied universally, or they can be typed to specific damage types, like **Resistance (Crushing)** or **Weakness (Fire)**. **Immunity** is always typed to specific damage types.

> [!IMPORTANT]
>
> - A target can have Resistance, Weakness, or Immunity against **Physical**, which covers any physical damage types.
> - A target can have Resistance, Weakness, or Immunity against **Energy**, which covers any energy damage types.

Multiple sources of Resistance, Weakness, and Immunity **do not stack**. In other words, if a character gets Resistance (Fire) from two separate sources, it still only counts once; they do not take a quarter of the damage.

Attacks that only deal Strain are not affected by Resistance, Weakness, and Immunity.

## Multiple Damage Types

To resolve Resistance, Weakness, and Immunity for attacks that have multiple damage types:

- **Does the target have Resistance to this attack?** Yes if it has Resistance to **all of the attack's damage types**, or if it has universal Resistance (e.g., the Brace reaction).
- **Does the target have Weakness to this attack?** Yes if it has Weakness to **at least one of the attack's damage types**, or if it has universal Weakness (e.g.,attack on the Mark).

If a target **has both Resistance and Weakness** against an attack, they **cancel out**, and the attack deals normal damage.

If a target has Immunity to **all of the attack's damage types**, then they have Immunity to the attack, which **overrides any Weakness** that they may have.

> [!NOTE]
>
> The decision to go with this resolution model is to simplify damage calculations and to speed up play.

> [!TIP]
>
> Mira has a flaming longsword that has the following attack tags: **Slashing**, **Piercing**, **Fire**. She attacks a target and rolls 10 damage.
>
> - If the target **Braces**, the target gains Resistance to the full attack, and takes 5 damage.
> - If the target has **Resistance (Slashing)** and **Resistance (Fire)**, they still take 10 damage, since Piercing is not resisted.
> - If the target has **Weakness (Fire)**, they take 20 damage, since they are weak against at least one of the damage types.
> - If the target has **Weakness (Fire)** and **Weakness (Piercing)**, they still only take 20 damage, since Weakness (and Resistance) does not stack.
> - If the target has **Weakness (Fire)** and also **Braces**, the Resistance and Weakness cancel out, and they take 10 damage.
