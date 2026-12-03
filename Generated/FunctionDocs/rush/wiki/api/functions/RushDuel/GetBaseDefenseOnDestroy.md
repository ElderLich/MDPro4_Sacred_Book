# RushDuel.GetBaseDefenseOnDestroy

Alias: `RD.GetBaseDefenseOnDestroy`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.GetBaseDefenseOnDestroy(c)
```

## Description

Returns zero when the card was destroyed in Maximum Mode. Otherwise returns its printed DEF, with a minimum of zero.

### Upstream source comment

```text
获取被破坏时的基础守备力
```


## Source

[`Rush/Utilities/RDFunction.lua:199`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDFunction.lua#L199)

```lua
function RushDuel.GetBaseDefenseOnDestroy(c)
    local def
    if RushDuel.IsPreviousMaximumMode(c) and c:IsReason(REASON_DESTROY) then
        def = 0
    else
        def = c:GetTextDefense()
    end
    return math.max(0, def)
end
```
