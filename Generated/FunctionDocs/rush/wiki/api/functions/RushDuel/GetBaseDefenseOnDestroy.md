# RushDuel.GetBaseDefenseOnDestroy

Alias: `RD.GetBaseDefenseOnDestroy`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.GetBaseDefenseOnDestroy(any c) -> any
```

## Description

Rush Duel helper declared in `RDFunction.lua`. Its argument names are extracted from the pinned source; parameter and return types have not yet been reviewed.

### Upstream source comment

```text
获取被破坏时的基础守备力
```

## Parameters

- `c` `any`: Type and behavior are not yet reviewed; see the source.

## Returns

- `any`: Return contract has not been reviewed; inspect the source below.

## Source

`Rush/Utilities/RDFunction.lua:199`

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
