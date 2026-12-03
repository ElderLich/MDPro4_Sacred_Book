# Card.CreateEffectRelation

## Signature

```lua
Card.CreateEffectRelation(Card c, Effect e) -> void
```

## Description

Creates a relation between c and effect e.
If e is the triggering effect of a current Chain Link, the relation is tied to that Chain Link; otherwise the core stores a direct effect relation.

## Parameters

- `c` `Card`
- `e` `Effect`

## Source

- [`libcard.cpp:3617`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3617)
- [`Define/def.lua:1158`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L1158)
