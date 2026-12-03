# Card.SetMaterial

## Signature

```lua
Card.SetMaterial(Card c, [Group|nil g]) -> void
```

## Description

Sets g as c's material group for a Summon, or clears c's materials when g is nil.

## Parameters

- `c` `Card`
- `g` `Group|nil` optional

## Source

- [`libcard.cpp:3572`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3572)
- [`Define/def.lua:864`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L864)
