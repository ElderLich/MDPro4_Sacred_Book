# Auxiliary.RegisterSynchroMaterialRequire

## Signature

```lua
Auxiliary.RegisterSynchroMaterialRequire(Card c, int tp, function f, int reset) -> void
```

## Description

Restricts tp's Extra Deck summons to Synchro Summons until reset. Each Synchro Material group must include a monster matching f. For core-managed Synchro procedures the Tuner must match.

## Parameters

- `c` `Card`
- `tp` `int`
- `f` `function` - Predicate receiving one candidate material.
- `reset` `int` - Reset mask for all three registered effects.

## Source

- [`Utilities/procedure.lua:2291`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Utilities/procedure.lua#L2291)

## Used By

[Explore 2 Standard card scripts referencing `Auxiliary.RegisterSynchroMaterialRequire`](/tools/script-explorer?format=standard&mode=code&q=Auxiliary.RegisterSynchroMaterialRequire).

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Ashtrata Tamayori | `31439641` | [Scripts/c31439641.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c31439641.lua) | 1 |
| Repair Genex Controller | `8173184` | [Scripts/c8173184.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c8173184.lua) | 1 |

## Script Examples

### Ashtrata Tamayori (`31439641`)

Source: [Scripts/c31439641.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c31439641.lua)

```lua
		end
	end
	aux.RegisterSynchroMaterialRequire(c,tp,s.tlmfilter,RESET_PHASE+PHASE_END)
end
function s.tlmfilter(c)
```

### Repair Genex Controller (`8173184`)

Source: [Scripts/c8173184.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c8173184.lua)

```lua
		Duel.Summon(tp,g:GetFirst(),true,nil)
	end
	aux.RegisterSynchroMaterialRequire(c,tp,s.tlmfilter,RESET_PHASE+PHASE_END)
end
function s.tlmfilter(c)
```
