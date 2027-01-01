# Damage

## Damage Types

All attacks have one or more damage types. The damage type interact with the target's **Resistance** and **Weakness**, as well as determine the kind of defense that can be used to mitigate the attack.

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

## Resistance and Weakness

Resistance and Weakness modify the amount of damage that a target may take from an attack:

- If a target has **Resistance** against an attack, damage is **halved** (minimum 0) before applying to Guard and Vitality.
- If a target has **Weakness** against an attack, damage is **doubled** before applying to Guard and Vitality.

Resistance and Weakness can apply universally to all damage types (like **Brace** or **attacks on Mark**), or they can be typed to specific damage types, like **Resistance (Crushing)** or **Weakness (Fire**).

> [!IMPORTANT]
>
> - A target can have **Resistance (Physical) or Weakness (Physical)**, which covers any of the physical damage types.
> - A target can have **Resistance (Energy) or Weakness (Energy)**, which covers any of the energy damage types.

Attacks that only deal Strain are not affected by Resistance and Weakness.

## Multiple Damage Types

To resolve Resistance and Weakness for attacks that have multiple damage types, follow the simple rule:

**Always resolve in a way that is the most disadvantageous to the target**.

- **Resistance** - The target has Resistance to an attack only if they have Resistance to **all of the attack's damage types**.
- **Weakness** - The target has Weakness to an attack if they have Weakness to **at least on of the attack's damage types**.

> [!NOTE]
>
> The decision to go with this resolution model is to simplify damage calculations and to speed up play.

> [!TIP]
>
> Mira has a flaming longsword that has the following attack tags: **Slashing**, **Piercing**, **Fire**. She attacks a target and rolls 10 damage.
>
> - If the target **Brace**, the target gains Resistance to the full attack, and take 5 damage.
> - If the target has **Resistance (Slashing)** and **Resistance (Fire)**, they still take the full 10 damage, since Piercing is not resisted.
> - If the target has **Weakness (Fire)**, they take 20 damage, since they are weak against at least one of the damage types.
