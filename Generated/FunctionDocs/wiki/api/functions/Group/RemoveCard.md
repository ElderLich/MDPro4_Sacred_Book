# Group.RemoveCard

## Signature

```lua
Group.RemoveCard(Group g, Card c) -> void
```

## Description

Removes c from g. The function mutates g unless g is read-only and returns no Lua value.

## Parameters

- `g` `Group`
- `c` `Card`

## Source

- [`libgroup.cpp:912`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libgroup.cpp#L912)
- [`Define/def.lua:3886`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L3886)
