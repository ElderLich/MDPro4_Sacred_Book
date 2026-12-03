# Card.GetFlagEffect

## Signature

```lua
Card.GetFlagEffect(Card c, int code) -> int
```

## Description

Returns how many flag effects with code are registered on c.
The return value is a count, not a boolean; compare it with 0 when testing whether a card marker exists.

## How To Use It

Use this to count matching card markers.

```lua
if c:GetFlagEffect(id)==0 then
    c:RegisterFlagEffect(id,RESET_EVENT+RESETS_STANDARD,0,1)
end
```

The return value is a count, not a boolean. Compare it with 0 when checking whether a marker exists.

## Related Functions

- [Card.RegisterFlagEffect](/api/functions/Card/RegisterFlagEffect)
- [Card.GetFlagEffectLabel](/api/functions/Card/GetFlagEffectLabel)
- [Card.ResetFlagEffect](/api/functions/Card/ResetFlagEffect)

## Parameters

- `c` `Card` - Card whose single-card flag effects are counted.
- `code` `int` - Flag-effect code; the core masks it with MAX_CARD_ID and adds EFFECT_FLAG_EFFECT.

## Returns

- `int` - Number of matching flag effects on c.

## Source

- [`libcard.cpp:3611`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3611)
- [`Define/def.lua:1123`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L1123)
