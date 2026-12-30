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
