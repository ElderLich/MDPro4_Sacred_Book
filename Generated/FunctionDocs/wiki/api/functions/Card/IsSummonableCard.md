# Card.IsSummonableCard

## Signature

```lua
Card.IsSummonableCard(Card c) -> bool
```

## Description

Checks whether c's card data represents a monster that is allowed to be Normal Summoned or Set by card kind.
This rejects non-monsters, Extra Deck monsters, Ritual Monsters, Special Summon-only monsters, and Tokens. It does not check current costs, Summon count, locations, or player restrictions.

## Parameters

- `c` `Card`

## Returns

- `bool`

## Source

- [`libcard.cpp:3630`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3630)
- [`Define/def.lua:1241`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L1241)
