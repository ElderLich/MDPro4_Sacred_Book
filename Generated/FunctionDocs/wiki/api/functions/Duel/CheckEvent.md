# Duel.CheckEvent

## Signature

```lua
Duel.CheckEvent(int event, [bool get_info]) -> bool,Group|nil,int|nil,int|nil,Effect|nil,int|nil,int|nil
```

## Description

Without get_info, returns whether event is present in the current event state.
With get_info true, returns true plus event cards, event player, event value, reason effect, reason, and reason player when found; otherwise returns false.

## Parameters

- `event` `int`
- `get_info` `bool` optional - default: false

## Returns

- `bool`
- `Group|nil` - Event cards when get_info succeeds.
- `int|nil` - Event player.
- `int|nil` - Event value.
- `Effect|nil` - Reason effect.
- `int|nil` - Reason.
- `int|nil` - Reason player.

## Source

- [`libduel.cpp:4898`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L4898)
- [`Define/def.lua:2236`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L2236)
