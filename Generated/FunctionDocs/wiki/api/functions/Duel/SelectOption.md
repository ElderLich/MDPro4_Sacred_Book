# Duel.SelectOption

## Signature

```lua
Duel.SelectOption(int player, int desc1, ... any) -> int
```

## Description

Shows player a list of description ids and returns the zero-based index of the selected option.
The selected description id is also announced to the client.

## Parameters

- `player` `int`
- `desc1` `int`
- `...` `any`

## Returns

- `int`

## Source

- [`libduel.cpp:5028`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L5028)
- [`Define/def.lua:3193`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L3193)
