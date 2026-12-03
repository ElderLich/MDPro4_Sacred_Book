# Card.IsStatus

## Signature

```lua
Card.IsStatus(Card c, int status) -> bool
```

## Description

Checks whether c currently has at least one status flag from status.
Common legality checks use this for temporary engine states such as STATUS_BATTLE_DESTROYED before allowing a Damage Step Quick Effect.

## Parameters

- `c` `Card` - Card whose current status flags are checked.
- `status` `int` - Status flag or combined status mask, such as STATUS_BATTLE_DESTROYED.

## Returns

- `bool` - true if c has any flag included in status.

## Source

- [`libcard.cpp:3562`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3562)
- [`Define/def.lua:808`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L808)
