# Card.CheckFusionSubstitute

## Signature

```lua
Card.CheckFusionSubstitute(Card c, Card fcard) -> bool
```

## Description

Checks whether c can substitute for a specifically named Fusion Material listed by Fusion Monster fcard.

## Parameters

- `c` `Card`
- `fcard` `Card`

## Returns

- `bool`

## Source

- [`libcard.cpp:3703`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3703)
- [`Define/def.lua:1723`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L1723)

## Used By

[Explore 6 Standard card scripts referencing `Card.CheckFusionSubstitute`](/tools/script-explorer?format=standard&mode=code&q=Card.CheckFusionSubstitute).

::: details Browse 6 matching cards

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Dragon Master Magia | `12381100` | [Scripts/c12381100.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c12381100.lua) | 1 |
| Windwitch - Crystal Bell | `25793414` | [Scripts/c25793414.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c25793414.lua) | 1 |
| Invoked Magistus Omega | `38423248` | [Scripts/c38423248.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c38423248.lua) | 1 |
| Mirrorjade the Iceblade Dragon | `44146295` | [Scripts/c44146295.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c44146295.lua) | 1 |
| Rune-Eyes Pendulum Dragon | `1516510` | [Scripts/c1516510.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c1516510.lua) | 1 |
| Elemental HERO Neos Knight | `72926163` | [Scripts/c72926163.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c72926163.lua) | 1 |

:::

## Script Examples

### Dragon Master Magia (`12381100`)

Source: [Scripts/c12381100.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c12381100.lua)

```lua
end
function s.ffilter1(c,fc)
	return c:IsFusionCode(23995346) or c:CheckFusionSubstitute(fc)
end
function s.ffilter2(c)
```

### Windwitch - Crystal Bell (`25793414`)

Source: [Scripts/c25793414.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c25793414.lua)

```lua
c25793414.material_type=TYPE_SYNCHRO
function c25793414.sfcfilter(c,fc)
	return (c:IsFusionCode(14577226) or c:CheckFusionSubstitute(fc)) and c:IsFusionType(TYPE_SYNCHRO)
end
function c25793414.synchro_fusion_check(tp,sg,fc)
```

### Invoked Magistus Omega (`38423248`)

Source: [Scripts/c38423248.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c38423248.lua)

```lua
s.material_type=TYPE_FUSION+TYPE_SYNCHRO+TYPE_XYZ+TYPE_LINK
function s.sfcfilter(c,fc)
	return c:IsFusionCode(86120751) or c:CheckFusionSubstitute(fc)
end
function s.synchro_fusion_check(tp,sg,fc)
```
