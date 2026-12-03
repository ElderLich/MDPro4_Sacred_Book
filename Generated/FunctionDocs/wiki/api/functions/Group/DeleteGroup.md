# Group.DeleteGroup

## Signature

```lua
Group.DeleteGroup(Group g) -> void
```

## Description

Releases a Group previously preserved with Group.KeepAlive so Lua can manage it normally again.
Calling this on an ordinary Group has no effect.

## Parameters

- `g` `Group`

## Source

- [`libgroup.cpp:907`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libgroup.cpp#L907)
- [`Define/def.lua:3861`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L3861)
