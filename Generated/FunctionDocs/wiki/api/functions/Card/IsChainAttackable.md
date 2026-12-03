# Card.IsChainAttackable

## Signature

```lua
Card.IsChainAttackable(Card c, [int ac], [bool monsteronly]) -> bool
```

## Description

Checks whether the current attacker can make another attack under chain-attack rules.
This core binding validates c but tests the duel's current attacker. ac defaults to 2, and monsteronly requires an attack target instead of allowing a direct attack.

## Parameters

- `c` `Card`
- `ac` `int` optional - default: 2
- `monsteronly` `bool` optional - default: false

## Returns

- `bool`

## Source

- [`libcard.cpp:3657`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3657)
- [`Define/def.lua:1427`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L1427)
