# Spell Basics

```
[MANEUVER] Cast a Spell
Vigor: Variable

Cast a spell.
```

Spellcasting in *CrossCut* is constructed at the moment of casting from two components:

- **Art** (the verb)
- **Resonance** (the noun)

The caster can also shape the spell across three spell dimensions: **range**, **duration**, and **area**.

The same Art works differently with each Resonance; the same Resonance produces radically different effects across different Arts. A small set of Arts combined with a growing set of Resonances yields hundreds of expressible spells.

## Casting a Spell

To cast a spell, the caster uses the **Cast a Spell** maneuver:

1. **Names an Art and a Resonance they have access to** - The Resonance must support the chosen Art (as specified in the Resonance description; if it doesn't have an entry for the Art, the combination is invalid).
2. **Decides how to further shape the spell** - i.e., upgrade the spell's range, duration, or area beyond the Art's **basic shape**.
3. **Pays the total Vigor cost** - The Art's base cost plus all spell-shaping upgrades.
4. **Make a spellcasting roll** - Roll using the caster's archetype-specified attribute (REA for Scholars, INS for Channelers, and so forth). Apply any penalties to the roll based on the chosen area shape.
5. **Resolve the spell effect based on the number of hits**.

## Arts and Resonances

Every spell is a combination of one **Art** and one **Resonance**:

- **Arts** provide the **structure**: base Vigor cost, basic shape (default range, duration, and area), defines shapeable dimensions, and the general effect bands (what each band of hits produces).
- **Resonances** provide the **substance**: how the spellcasting roll resolves, what damage type or attack tags the spell carries, what conditions it applies, and any other *reshaping* of the Art's default behavior to suit the Resonance's fiction.

A Resonance lists each Art it supports as a separate entry in its stat block. If a Resonance does not have an entry for an Art, that combination cannot be cast.

There are **10 Arts** in total:

| Art       | Type        | Mastery Slots | Description                                                  |
| --------- | ----------- | ------------- | ------------------------------------------------------------ |
| Rend      | Attack      | 1             | **Direct, instantaneous harm** - the bolt, lash, or jet of the Resonance's power. |
| Afflict   | Attack      | 1             | **A curse that takes root in the target** - the condition is the point; direct harm is incidental. |
| Bolster   | Utility     | 1             | **A transient boon** - protection, power, or insight, shaped by the Resonance. |
| Mend      | Restoration | 1             | **Restore what the Resonance's nature can undo** - knitting Vitality, unspooling Strain. |
| Imbue     | Utility     | TBD           | **The Resonance invested into a thing** - enchanted arms, warded doors, animated servants. |
| Compel    | Attack      | TBD           | **Will imposed upon a creature** - commanded, bound, or driven against its own intent. |
| Impel     | Attack      | TBD           | **The Resonance as force** - pushing, pulling,  lifting, or anchoring a body or object through space. |
| Conjure   | Utility     | TBD           | **The Resonance made manifest** - matter or creature called into being where nothing was. |
| Scry      | Utility     | TBD           | **Perception extended beyond the senses** - the distant, the hidden, the yet-to-come. |
| Transform | Utility     | TBD           | **Form remade** - a body or object reshaped in the Resonance's image. |

Here are some **sample Resonances**:

| Resonance | Mastery Slots | Description                                                  |
| --------- | ------------- | ------------------------------------------------------------ |
| Ignis     | 1             | **Fire and flame** - heat, hunger, transformation through consumption. Ignis takes; Ignis reveals. |
| Lux       | 2             | **Light made manifest** - banishing darkness, revealing truth, scouring corruption. Certainty wielded against shadow. |
| Mens      | 1             | **The realm of thought, will, and perception** - no armor guards the mind; only the mind itself does. |
| Tempus    | 2             | **The flow of moments themselves** - hastening, slowing, revealing. The rarest Resonance; every act has its proper instant. |
| Terra     | 1             | **The stubborn weight of the world** - pressing, crushing, grounding. Immovable, until something stronger moves it. |



## Grazing with a Spell

When a spellcasting roll produces **0 hits**, the caster takes **1 Strain**. If the caster has performed spell-shaping on the spell beyond the spell's basic shape, they take **2 Strain** instead. Note that the *graze* effect for the spell still applies.

## When a Caster is Defeated

If a spell still has remaining duration, the spell **ends immediately if its caster becomes Defeated**. The persistent magic was sustained by the caster's conscious effort; without the caster acting, the spell dissolves. Note that this doesn't automatically apply to **Lost** characters, although the GM may instruct the Lost player to drop a sustained spell during their turn.

## Spells as Attacks

If the spell is an attack, it follows all of the standard rules for attacks, including allowing reactive defenses to interact with it, unless the attack is tagged as **Indefensible**.

By default, spell attacks can target Edge/Mark hit locations, unless the attack is tagged as **Imprecise**, in which case it can only target Mass. Similarly, spell attacks are affected by cover, unless the attack is tagged as **Pervasive**. Any spells that affects an area automatically gains the **Imprecise** and **Pervasive** tags.

Some spells will state that they are **Opposable**, in which case the target can oppose the spell using an opposition roll. Opposing is free: it is not a reaction and costs no Vigor. Spells that are both **Indefensible** and **Opposable** have the opposition roll as their only defense.

## Special Spellcasting Maneuvers

There are two notable maneuvers related to spellcasting that are worth highlighting:

| Maneuver                         | Vigor Cost | Description                                                  |
| -------------------------------- | ---------- | ------------------------------------------------------------ |
| Push the Craft (Scholar ability) | Free       | When you **cast a spell**, before rolling, you may **take Strain** voluntarily up to **MIND**; each Strain taken grants **+1d bonus on the spellcasting roll**. |
| Sustained Casting (mastery)      | 1          | If you have a spell with a duration that ends after the current round, you can **extend the spell's duration by 1 round**. If the caster has multiple duration spells active at the same time, Sustained Casting must be paid separately for each different spell. |

## List of Arts and Resonances

For a full list of Arts and Resonances, refer to the separate document: `CrossCut — Spellcasting Compendium`.
