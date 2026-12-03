# Card.IsXyzLevel

## Signature

```lua
Card.IsXyzLevel(Card c, Card xyzc, int lv) -> bool
```

## Description

Checks whether c can provide Xyz Level lv for Xyz Monster xyzc.

## Parameters

- `c` `Card`
- `xyzc` `Card`
- `lv` `int`

## Returns

- `bool`

## Source

- [`libcard.cpp:3466`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3466)
- [`Define/def.lua:241`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L241)

## Guided Examples

Learn how to use this function in context:

- [Xyz Procedure Guide](/learn/xyz-procedure)

## Used By

[Explore 4 Standard card scripts referencing `Card.IsXyzLevel`](/tools/script-explorer?format=standard&mode=code&q=Card.IsXyzLevel).

::: details Browse 4 matching cards

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Eclipse Twins | `45852939` | [Scripts/c45852939.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c45852939.lua) | 1 |
| Rilliona, the Wondrous Magistus Witch Wardrobe | `74689476` | [Scripts/c74689476.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c74689476.lua) | 1 |
| Gigantic Spright | `54498517` | [Scripts/c54498517.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c54498517.lua) | 1 |
| Virtual World Dragon - Longlong | `61641818` | [Scripts/c61641818.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c61641818.lua) | 1 |

:::

## Script Examples

### Eclipse Twins (`45852939`)

Source: [Scripts/c45852939.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c45852939.lua)

```lua
end
function s.mfilter(c,xyzc)
	return c:IsXyzLevel(xyzc,4) or c:IsRank(4)
end
function s.xatkcon(e,tp,eg,ep,ev,re,r,rp)
```

### Rilliona, the Wondrous Magistus Witch Wardrobe (`74689476`)

Source: [Scripts/c74689476.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c74689476.lua)

```lua
end
function c74689476.mfilter(c,xyzc)
	return c:IsXyzType(TYPE_MONSTER) and c:IsXyzLevel(xyzc,4) and c:IsRace(RACE_SPELLCASTER)
end
function c74689476.xyzcheck(g)
```

### Gigantic Spright (`54498517`)

Source: [Scripts/c54498517.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c54498517.lua)

```lua
end
function c54498517.mfilter(c,xyzc)
	return c:IsXyzLevel(xyzc,2) or c:IsLink(2)
end
function c54498517.adcon(e)
```
