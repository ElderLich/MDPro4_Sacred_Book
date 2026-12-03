# Debug.ReloadFieldBegin

## Signature

```lua
Debug.ReloadFieldBegin(int flag, [int rule]) -> void
```

## Description

Clears the duel and starts a field reload with duel option flag and optional rule; when rule is omitted, obsolete ruling flags choose rule 1, otherwise the current rule is used.

## Parameters

- `flag` `int`
- `rule` `int` optional

## Source

- [`libdebug.cpp:212`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libdebug.cpp#L212)
- [`Define/def.lua:4168`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L4168)

## Used By

The Standard card-script index contains no direct reference to `Debug.ReloadFieldBegin`.
