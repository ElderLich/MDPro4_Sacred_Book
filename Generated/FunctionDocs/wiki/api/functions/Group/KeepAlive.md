# Group.KeepAlive

## Signature

```lua
Group.KeepAlive(Group g) -> void
```

## Description

Prevents g from being automatically released by Lua until Group.DeleteGroup is called.
Use this when a selected Group is stored on an Effect with SetLabelObject or otherwise needs to survive into a later callback. Pair it with Group.DeleteGroup when the delayed effect is done.

## Parameters

- `g` `Group` - Group to preserve until DeleteGroup is called.

## Source

- [`libgroup.cpp:906`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libgroup.cpp#L906)
- [`Define/def.lua:3857`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L3857)
