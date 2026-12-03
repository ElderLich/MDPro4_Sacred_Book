# Duel.ChangeTargetParam

## Signature

```lua
Duel.ChangeTargetParam(int chainc, int param) -> void
```

## Description

Changes target parameter data for Chain Link count to param.

## Parameters

- `chainc` `int`
- `param` `int`

## Source

- [`libduel.cpp:4930`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L4930)
- [`Define/def.lua:2451`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L2451)

## Guided Examples

Learn how to use this function in context:

- [Player-Targeted Effects](/learn/player-targeted-effects)

## Used By

[Explore 1 Standard card script referencing `Duel.ChangeTargetParam`](/tools/script-explorer?format=standard&mode=code&q=Duel.ChangeTargetParam).

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Engraver of the Mark | `50078320` | [Scripts/c50078320.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c50078320.lua) | 1 |

## Script Examples

### Engraver of the Mark (`50078320`)

Source: [Scripts/c50078320.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c50078320.lua)

```lua
		ac=Duel.AnnounceCard(tp,table.unpack(afilter))
	end
	Duel.ChangeTargetParam(ev,ac)
end
function c50078320.desfilter(c)
```
