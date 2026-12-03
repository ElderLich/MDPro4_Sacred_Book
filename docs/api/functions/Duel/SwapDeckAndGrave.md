# Duel.SwapDeckAndGrave

## Signature

```lua
Duel.SwapDeckAndGrave(int player) -> void
```

## Description

For Exchange of the Spirit-style effects, swaps player's Deck and Graveyard.

## Parameters

- `player` `int`

## Source

- [`libduel.cpp:5076`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L5076)
- [`Define/def.lua:3522`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L3522)

## Used By

[Explore 1 Standard card script referencing `Duel.SwapDeckAndGrave`](/tools/script-explorer?format=standard&mode=code&q=Duel.SwapDeckAndGrave).

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Exchange of the Spirit | `17484499` | [Scripts/c17484499.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c17484499.lua) | 2 |

## Script Examples

### Exchange of the Spirit (`17484499`)

Source: [Scripts/c17484499.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c17484499.lua)

```lua
	local g=Duel.GetFieldGroup(tp,LOCATION_GRAVE,LOCATION_GRAVE)
	if aux.NecroValleyNegateCheck(g) then return end
	Duel.SwapDeckAndGrave(tp)
	Duel.SwapDeckAndGrave(1-tp)
end
```
