# Equipment

Characters can carry three kinds of equipment:

- **Gear** - Weapons, armor, and spell foci, limited by **gear slots**.
- **Wondrous items** - Magical items with special benefits, limited by **wondrous item slots**.
- **Consumables** - Single-use items, tracked as **consumable points** rather than as individual items.

> [!IMPORTANT]
>
> Standard adventuring gear is not tracked. It is assumed that every character has reasonable access to any piece of mundane adventuring gear, and thus it doesn't have to be accounted for on their character sheet. Similarly, players who receive McGuffins, maps, or other plot-specific items are assumed to just be carrying them without needing to be accounted for on their character sheet.

## Gear

Every character starts out with **3 gear slots**, which can be used to equip **weapons**, **armor**, or **spell foci**.

Characters can freely choose the combination of gear they want to equip, but they can only equip **one armor** at a time.

By default, characters only have access to **Light weapons** and **Standard armor**. Martial archetypes may grant access to other kinds of weapons and armor, and spellcasting archetypes will grant access to spell foci.

### Weapons

Weapons are gear that are used for attacking in combat. Here is an example weapons stat block:

```
[WEAPON] Longsword
Tags: Slashing/Piercing, Melee 1, Deflect
Class: Medium
Attribute: POW
Damage: 5S + 2
```

Explanation:

- **Tags** descibe the mechanical characteristics and traits of the weapons, including the damage type.

- There are four weapon **classes**:

  - **Light**, **Medium**, **Heavy** - these weapons require **1 gear slot** to equip.

  - **Superheavy** weapons - these weapons require **2 gear slots** to equip.

- The **attribute** determines which attribute to use to make an attack roll with this weapon, usually either POW or AGI.

  - If the attribute is written as POW/AGI, then the character can choose which attribute to use for attacks.

- **Damage** is calculated based on a formula, where *S* represents the number of successes on the attack roll.

> [!IMPORTANT]
>
> For a full list of available weapons, refer to the [Weapons Catalog](../catalog/equipment/weapons.md).

#### Combination Weapons

A combination weapon is two or more weapon parts that share the **Combo** tag and must be equipped together. Each part is a full weapon (with its own weight class, tags, attribute, and damage) and can be used to attack independently. The assembled combination weapon occupies **one fewer gear slot than the sum of its parts (minimum 1)**.

> [!TIP]
>
> A "Gun-Sword" combination weapon consists of two medium parts, each of which usually costs 1 gear slot to equip. Together, a character can equip this combination weapon using only 1 slot instead of 2.
>
> A "Cannon-Sword" combination weapon that consists of a superheavy part (usually costs 2 slots) + a medium part (1 slot) can be equipped with only 2 slots instead of 3.

The individual parts of a combination weapon can be disabled separately.

#### Improvised Weapons

If the combat scene requires the character to use an improvised weapon, the GM will choose an existing weapon as a template that best matches the nature of the improvised weapon. Improvised weapons behave exactly like the chosen weapon template, but it deals **half damage** (minimum 1).

A character can at most be using/holding one improvised weapon at a time (doesn't take up gear slots).

Superheavy weapons cannot be used as templates for improvised weapons.

#### Unarmed Attack

By default, all characters will have the **Unarmed Attack** weapon always equipped. This does not take up any gear slots.

```
[WEAPON] Unarmed Attack
Tags: Crushing, Melee 1
Class: Light
Attribute: POW/AGI
Damage: 3S + 1
```

### Armor

Armor is gear that is used for protection. All characters can only equip at most one armor at a time, no matter how many gear slots they have. Here is an example armor stat block:

```
[ARMOR] Chain Shirt
Class: Martial

Effect: +2 Guard
Penalty: none
```

Explanation:

- There are two armor **classes** - **Standard** and **Martial**.
- The **effect** describes the protection effect, usually in the form of offering additional Guard or resistances.
- The **penalty** describes any penalties for equipping the armor. This usually applies to heavier armor, which incurs a penalty modifier to AGI action rolls.

> [!IMPORTANT]
>
> For a full list of available armor, refer to the [Armor Catalog](../catalog/equipment/armor.md).

## Spell Focus

Spellcasting archetypes (e.g., Scholar and Channeler) can use their gear slots to equip a **spell focus** (plural: spell foci). This represents a trinket or gadget that helps the spellcaster with casting spells. It can take the shape of a wand, staff, amulet, crystal, spell book, holy symbol, tattoo, etc. - the flavor can be player chosen, but they share the same mechanics.

There is no limit to the number of spell foci that a character can equip, as long as they have enough gear slots. The effects of all equipped spell foci apply simultaneously. However, a character can benefit from only one copy of any given type of spell focus.

If a spellcaster attempts to cast a spell without a spell focus equipped (e.g., if it is lost, disabled, stolen, or deliberately removed), the spellcasting roll takes a **-1d penalty**.

All spellcasting archetypes will receive a **basic spell focus** with no special abilities; it simply enables casting at full effectiveness while equipped.

> [!IMPORTANT]
>
> For a full list of available spell foci, refer to the [Spell Focus Catalog](../catalog/equipment/spell-focus.md).

## Wondrous Items

Wondrous items are **unique magical items** that grant the wielder special abilities or bonuses. Wondrous items are unlike normal gear, and need to be equipped into a **wondrous item slot**.

Every character has a number of **wonderous item slots equal to their MIND aspect value**. If their MIND is 0, then they are not mentally strong enough to tackle the strain from using a wondrous item.

Starting characters don't receive any wondrous items; they are earned and discovered through adventure.

> [!IMPORTANT]
>
> For a full list of available wondrous items, refer to the [Wondrous Items Catalog](../catalog/equipment/wondrous-items.md).

## Consumables

Consumables are **single-use items** that can be used for healing, buffing, de-buffing, or even attacking. Adventurers are assumed to be generally well prepared and always in possession of a good mix of consumables for most situations. Consumables are not tracked individually, but instead are represented using **consumable points**.

All characters start out with **2 consumable points**.

To use a consumable, a character will mark off a consumable point, and they can apply the effect of any consumable that they have access to.

By default, all characters have access to **common consumables**. As characters go on adventures, they may discover and gain access to special and rare consumables.

> [!IMPORTANT]
>
> For a full list of available consumables, refer to the [Consumables Catalog](../catalog/equipment/consumables.md).

## Disabling Equipment

There could be abilities or events that cause a character's equipment to be disabled. Disabled equipment still resides on the character sheet, but they do not grant any passive benefits, and cannot be used until the cause of the disabling is rectified:

- Disabled **weapons** cannot be used for attacks or to deflect.
- Disabled **armor** do not offer their protection effect any more. However, the armor penalty (if any) still applies.
- Disabled **spell focus** do not count towards a spellcaster having a spell focus equipped anymore (-1d penalty on spellcasting rolls).
- Disabled **wondrous items** do not grant their active nor passive benefits anymore.
- If something causes a character's **consumables** to be disabled, they mark off a consumable point.

## Step 5 - Choose Equipment

The character can pick gear to fill out their 3 starting gear slots. The gear that they can choose is based on what their chosen archetypes provide access to.

> [!TIP]
>
> Mira is a Warrior, so aside from Light weapons, she also can equip Medium, Heavy, and Superheavy weapons. For armor, she can use both Standard and Martial armor.
>
> For Mira's 3 gear slots, chooses the following:
>
> 1. **Rapier** for close quarters combat.
> 2. **Shortbow** for ranged attacks.
> 3. **Chain Shirt** for protection.
>
> She does not start with any wondrous items, although her MIND 1 allows her to equip one.
>
> Mira starts out with 2 consumable points.

------

Next, we will flesh out a bit more about Mira's backstory, and create her [Threads](threads.md).
