# Group.Sub

## Signature

```lua
Group.Sub(Group g1, Group g2) -> void
```

## Description

Removes every card in g2 from g1. g1 is mutated unless it is read-only; g2 is not changed.

## Parameters

- `g1` `Group`
- `g2` `Group`

## Source

- [`libgroup.cpp:935`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libgroup.cpp#L935)
- [`Define/def.lua:4086`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L4086)
