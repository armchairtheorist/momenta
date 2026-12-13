# Arts

An Art stat block declares the *structure* of casting it — the cost, the default shape, what dimensions can be shaped, and the band ladder for effect resolution. It does NOT carry damage types, conditions, or defense classifications — those come from the Resonance.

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

**The Art list is closed; Resonances are the open surface.** The Arts above are the load-bearing frame of the magic system — the shaping economy, the type table, and the tag grammar all hang off them, so modifying an Art cascades through everything. Resonances, by contrast, are structurally inert to add: invent freely, price access at 1 mastery slot (2 for rare and powerful ones), and ship each new Resonance with its access mastery.

The standard Art template:

```
[ART] Art Name (Type)
Base Cost: X Vigor
Basic Shape:
- Range: X (Shapeable / Fixed)
- Duration: X (Shapeable / Fixed)
- Area: X (Shapeable / Fixed)

Description: [evocative line(s) on the Art's fiction]

Effect:
- 0s: effect. Caster takes Strain from grazing.
- 1s: effect.
- 2s: effect.
- 3+: effect.
- OF: Overflow - any additional effects per additional success above 3.

[any Art-specific universal mechanics]
```



## Rend

```
[ART] Rend (Attack)
Base Cost: 2 Vigor
Basic Shape:
- Range: SEN (Shapeable)
- Duration: instantaneous (Fixed)
- Area: single target (Shapeable)

Description: Channels the raw power of the applied Resonance into direct harm against a foe. The bolt, lash, or jet of damage - instantaneous and singular.

Rend has two effect ladders - one for Vitality and one for Strain. The Resonance's Rend entry will specify which ladder applies.

Effect (Vitality):
- 0s: 2 damage. Caster takes Strain from grazing.
- 1s: 5 damage.
- 2s: 10 damage + 1 stack of [Resonance-defined condition].
- 3+: 16 damage + 3 stacks of [Resonance-defined condition].
- OF: +6 damage / success

Effect (Strain):
- 0s: 1 Strain. Caster takes Strain from grazing.
- 1s: 2 Strain.
- 2s: 3 Strain + 1 stack of [Resonance-defined condition].
- 3+: 5 Strain + 3 stacks of [Resonance-defined condition].
- OF: +2 Strain / success

If the [Resonance-defined condition] is non-stackable, the condition will just be applied at 2 and 3+ successes.

Default attack tags: "Melee 1" when delivered at Touch, otherwise "Range N" (N = spell range); "Imprecise" + "Seeking" if area effect.
```



## Afflict

```
[ART] Afflict (Attack)
Base Cost: 2 Vigor
Basic Shape:
- Range: Touch (Shapeable)
- Duration: 1 round (Shapeable)
- Area: single target (Shapeable)

Description: Channels the Resonance into a curse that takes root in the target. The affliction is the point, direct harm is incidental.

Effect:
- 0s: 1 damage. Caster takes Strain from grazing.
- 1s: 1 stack of [Resonance-defined condition].
- 2s: 2 stacks of [Resonance-defined condition].
- 3+: 3 stacks of [Resonance-defined condition].
- OF: +2 damage / success

While an Afflict spell is still active on the target, if the condition inflicted on a target is reduced (either through auto-clear or roll-to-clear) - for each stack removed, the caster may take 1 Strain to restore it.

If the [Resonance-defined condition] is non-stackable, the condition will just be applied at 1+ successes.

Afflict ends immediately if the caster is Defeated.

Default attack tags: "Melee 1" when delivered at Touch, otherwise "Range N" (N = spell range); "Imprecise" + "Seeking" if area effect.
```



## Bolster

```
[ART] Bolster (Utility)
Base Cost: 2 Vigor
Basic Shape:
- Range: Self (Shapeable)
- Duration: 1 round (Shapeable)
- Area: single target (Shapeable)

Description: Channels the Resonance to grant the target a transient boon - protection, power, Vigor, or insight - shaped by the Resonance that powers it.

Effect:
- 0s: Apply the [Resonance-defined bolster effect] for 1 round only,
      regardless of the duration shape. Caster takes Strain from grazing.
- 1s: Apply the [Resonance-defined bolster effect] for the duration.
- 2s: Apply the [Resonance-defined bolster effect],
      and target gains +1d to all [Resonance-defined qualifying rolls] for the duration.
- 3+: Apply the [Resonance-defined bolster effect],
      and target gains +2d to all [Resonance-defined qualifying rolls] for the duration.
- OF: +2 Guard / success.

Bolster ends immediately if the caster is Defeated.
```



## Mend

```
[ART] Mend (Restoration)
Base Cost: 2 Vigor
Basic Shape:
- Range: Touch (Shapeable)
- Duration: instantaneous (Fixed)
- Area: single target (Shapeable)

Description: Channels the Resonance to restore - knitting Wounds, unspooling stress, releasing accumulated harm. The mage's hands carry the Resonance into the target's body or mind, undoing damage the Resonance's nature can undo.

Mend has two effect ladders - one for Vitality and one for Strain. The Resonance's Mend entry will specify which ladder applies. Some Resonances support only one ladder, and some may support both.

Effect (Vitality):
- 0s: Target gains +5 Guard. Caster takes Strain from grazing.
- 1s: Target recovers Vitality equal to half their maximum.
      Caster or target spends 1 Resolve (caster's choice).
- 2s: Target recovers Vitality to full.
      Caster or target spends 1 Resolve (caster's choice).
- 3+: Target recovers Vitality to full and gains the [Resonance-defined bonus effect]
      Caster or target spends 1 Resolve (caster's choice).
- OF: +3 Guard / success.

Effect (Strain):
- 0s: Target clears 1 Strain. Caster takes Strain from grazing.
- 1s: Target clears 2 Strain.
- 2s: Target clears 3 Strain.
- 3+: Target clears 5 Strain and gains the [Resonance-defined bonus effect]
- OF: +2 additional Strain cleared / success.
```
