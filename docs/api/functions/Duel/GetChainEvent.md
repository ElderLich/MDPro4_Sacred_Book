# Duel.GetChainEvent

## Signature

```lua
Duel.GetChainEvent(int count) -> Group,int,int,Effect,int,int
```

## Description

Returns the event group, event player, event value, reason effect, reason, and reason player stored on Chain Link count.

## Parameters

- `count` `int`

## Returns

- `Group` - Event cards.
- `int` - Event player.
- `int` - Event value.
- `Effect` - Reason effect.
- `int` - Reason flags.
- `int` - Reason player.

## Source

- [`libduel.cpp:4952`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L4952)
- [`Define/def.lua:2617`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L2617)

## Used By

The Standard card-script index contains no direct reference to `Duel.GetChainEvent`.
