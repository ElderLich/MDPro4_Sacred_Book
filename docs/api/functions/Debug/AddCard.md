# Debug.AddCard

## Signature

```lua
Debug.AddCard(int code, int owner, int player, int location, int seq, int pos, [bool proc]) -> Card|nil
```

## Description

Creates a card with code and places it in the requested test field location, or attaches it as Xyz Material if an occupied Monster Zone contains an Xyz Monster; proc marks its procedure complete.

## Parameters

- `code` `int`
- `owner` `int`
- `player` `int`
- `location` `int`
- `seq` `int`
- `pos` `int`
- `proc` `bool` optional

## Returns

- `Card|nil`

## Source

- [`libdebug.cpp:206`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libdebug.cpp#L206)
- [`Define/def.lua:4129`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L4129)

## Used By

The Standard card-script index contains no direct reference to `Debug.AddCard`.
