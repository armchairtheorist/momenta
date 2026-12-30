# Rend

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
