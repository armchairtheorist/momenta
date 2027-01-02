# Equipment

Characters can carry three kinds of equipment:

- **Gear** - Weapons, armor, and spell foci, limited by **gear slots**.
- **Relics** - Magical items with special benefits, limited by **relic slots**.
- **Consumables** - Single-use items, tracked as **consumable points** rather than as individual items.

> [!IMPORTANT]
>
> Standard adventuring gear is not tracked. It is assumed that every character has reasonable access to any piece of mundane adventuring gear, and thus it doesn't have to be accounted for on their character sheet. Similarly, players who receive MacGuffins, maps, or other plot-specific items are assumed to be carrying them without needing to be accounted for on their character sheet.

## Gear

Every character starts out with **3 gear slots**, which can be used to equip **weapons**, **armor**, or **spell foci**. Some archetype abilities and masteries may increase a character's gear slots.

Characters can freely choose the combination of gear they want to equip, but they can only equip **one armor** at a time.

By default, characters only have access to **Light weapons** and **Standard armor**. Martial archetypes may grant access to other kinds of weapons and armor, and spellcasting archetypes will grant access to spell foci.

Gear can be freely swapped during interludes and downtime.

### Weapons

Weapons are gear that are used for attacking in combat. Here is an example weapon stat block:

```
[WEAPON] Longsword
Tags: Slashing, Piercing, Melee 1, Deflect
Weight Class: Medium
Attribute: POW
Damage: 5H + 2
```

Explanation:

- **Tags** describe the mechanical characteristics and traits of the weapons, including the damage types.

- There are four weapon **weight classes**:

  - **Light**, **Medium**, **Heavy** - these weapons require **1 gear slot** to equip.

  - **Superheavy** weapons - these weapons require **2 gear slots** to equip.

- The **attribute** determines which attribute to use to make an attack roll with this weapon, usually either POW or AGI.

  - If the attribute is written as POW/AGI, then the character can choose which attribute to use for attacks.

- **Damage** is calculated based on a formula, where *H* represents the number of hits on the attack roll.

> [!IMPORTANT]
>
> For a full list of available weapons, refer to the [Weapons Compendium](../compendium/weapons.md).

All characters always have the **Unarmed Attack** weapon equipped. This does not take up any gear slots.

```
[WEAPON] Unarmed Attack
Tags: Crushing, Melee 1
Weight Class: Light
Attribute: POW/AGI
Damage: 3H + 1
```

### Armor

Armor is gear that is used for protection. All characters can only equip at most one armor at a time, no matter how many gear slots they have. Here is an example armor stat block:

```
[ARMOR] Plate Armor
Type: Martial
Protection: +3 Max Guard

-1d penalty on all AGI action rolls.
```

Explanation:

- There are two **armor types** - **Standard** and **Martial**.
- **Protection** describes the protection benefit, usually in the form of granting bonus Max Guard or resistances.
- If there are any **penalties** for equipping the armor, it will be specified too. This usually applies to heavier armor, which incurs a penalty modifier to AGI action rolls.

> [!IMPORTANT]
>
> For a full list of available armor, refer to the [Armor Compendium](../compendium/armor.md).

### Spell Focus

Spellcasting archetypes (e.g., Scholar and Channeler) can use their gear slots to equip a spell focus (plural: spell foci). This represents a trinket or gadget that helps the spellcaster with casting spells. It can take the shape of a wand, staff, amulet, crystal, spell book, holy symbol, tattoo, etc. - the flavor can be player chosen, but they share the same mechanics.

There is no limit to the number of spell foci that a character can equip, as long as they have enough gear slots. The effects of all equipped spell foci apply simultaneously. However, a character can benefit from only one copy of any given type of spell focus.

If a spellcaster attempts to **cast a spell without a spell focus equipped** (e.g., if it is lost, disabled, stolen, or deliberately removed), the spell roll takes a **-2d penalty**.

Every spellcasting archetype grants access to a **basic spell focus**, which is the default spell focus that every spellcaster starts with. It takes up 1 gear slot like any other spell focus, and it has no other special abilities; it simply allows casting without the spell roll penalty.

Other spell foci can be earned and discovered through adventure.

> [!IMPORTANT]
>
> For a full list of available spell foci, refer to the [Spell Focus Compendium](../compendium/spell-focus.md).

## Relics

Relics are **unique magical items** that grant the wielder special abilities or bonuses. Relics are unlike normal gear, and need to be equipped into a relic slot to gain the benefits.

Every character has a number of **relic slots equal to their MIND**. If their MIND is 0, then they are not mentally strong enough to tackle the strain from using a relic.

Starting characters don't receive any relics; they are earned and discovered through adventure.

If a character is holding onto multiple relics, they can be freely swapped during interludes and downtime.

> [!IMPORTANT]
>
> For a full list of available relics, refer to the [Relics Compendium](../compendium/relics.md).

## Consumables

Consumables are **single-use items** that can be used for healing, buffing, de-buffing, or even attacking. Adventurers are assumed to be well prepared, with a good mix of consumables for most situations. Consumables are not tracked individually, but instead are represented using consumable points.

All characters start out with **2 consumable points**, which is also the maximum number of consumable points they can have (archetype abilities or masteries could increase this).

To use a consumable, a character will mark off a consumable point, and they can apply the effect of any consumable that they have access to.

Consumable points can be restocked during interludes and downtime.

By default, all characters have access to **common consumables**. As characters go on adventures, they may discover and gain access to special and rare consumables.

> [!IMPORTANT]
>
> For a full list of available consumables, refer to the [Consumables Compendium](../compendium/consumables.md).

## Disabling Equipment

A character's equipment may become disabled. Disabled equipment still resides on the character sheet, but they do not grant any passive benefits, and cannot be used until the cause of the disabling is rectified:

- Disabled **weapons** cannot be used for attacks or to deflect.
- Disabled **armor** does not offer its protection effect any more. However, the armor penalty (if any) still applies.
- A disabled **spell focus** does not count towards a spellcaster having a spell focus equipped anymore (-1d penalty on spell rolls).
- Disabled **relics** do not grant their active nor passive benefits anymore.

If something causes a character's **consumables** to be disabled, they lose a consumable point.

## STEP 6 - Choose Equipment

The character can pick gear to fill out their 3 starting gear slots. The gear that they can choose is based on what their chosen archetypes provide access to.

> [!TIP]
>
> Mira is a Warrior, so aside from Light weapons, she also can equip Medium, Heavy, and Superheavy weapons. For armor, she can use both Standard and Martial armor.
>
> For Mira's 3 gear slots, she chooses the following:
>
> 1. **Rapier** for close quarters combat.
> 2. **Shortbow** for ranged attacks.
> 3. **Chain Shirt** for protection.
>
> She does not start with any relics, although her MIND 1 allows her to equip one if she finds one.
>
> Mira starts out with 2 consumable points.

------

Next, we will flesh out a bit more about Mira's backstory, and create her [threads](threads.md).
