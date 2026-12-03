# Duel.SetFusionMaterial

## Signature

```lua
Duel.SetFusionMaterial(Group g) -> void
```

## Description

Replaces the core's current Fusion Material set with the cards in g.
Fusion Material procedure operations use this after selecting a legal group so the later Fusion Summon operation can read the selected materials.
This function records the selection only; it does not move the materials or return a value.

## Parameters

- `g` `Group`

## Source

- [`libduel.cpp:4994`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L4994)
- [`Define/def.lua:2937`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L2937)

## Guided Examples

Learn how to use this function in context:

- [Fusion Procedure Guide](/learn/fusion-procedure)

## Used By

[Explore 5 Standard card scripts referencing `Duel.SetFusionMaterial`](/tools/script-explorer?format=standard&mode=code&q=Duel.SetFusionMaterial).

::: details Browse 5 matching cards

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| [El Shaddoll Apkallone](/examples/cards/50907446) | `50907446` | [Scripts/c50907446.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c50907446.lua) | 1 |
| [El Shaddoll Meshachrer](/examples/cards/32467459) | `32467459` | [Scripts/c32467459.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c32467459.lua) | 1 |
| Dragon Master Magia | `12381100` | [Scripts/c12381100.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c12381100.lua) | 1 |
| Hyperinvoked Aeon | `33166263` | [Scripts/c33166263.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c33166263.lua) | 1 |
| Alba System Dogmatikalamity | `93053159` | [Scripts/c93053159.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c93053159.lua) | 1 |

:::

## Script Examples

### El Shaddoll Apkallone (`50907446`)

Source: [Scripts/c50907446.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c50907446.lua)

```lua
		g:Merge(sg)
	end
	Duel.SetFusionMaterial(g)
end
```

### El Shaddoll Meshachrer (`32467459`)

Source: [Scripts/c32467459.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c32467459.lua)

```lua
		fc:RemoveCounter(tp,0x16,3,REASON_EFFECT)
	end
	Duel.SetFusionMaterial(g)
end
```

### Dragon Master Magia (`12381100`)

Source: [Scripts/c12381100.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c12381100.lua)

```lua
	Duel.Hint(HINT_SELECTMSG,tp,HINTMSG_FMATERIAL)
	local g=mg:SelectSubGroup(tp,s.fcheck,false,2,4,c,tp,gc,chkf)
	Duel.SetFusionMaterial(g)
end
function s.ultimate_fusion_check(tp,sg,fc)
```
