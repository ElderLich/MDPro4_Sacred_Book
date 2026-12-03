# RushDuel.OnlySpecialSummonByEffect

Alias: `RD.OnlySpecialSummonByEffect`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.OnlySpecialSummonByEffect(any card, any filter) -> any
```

## Description

Rush Duel helper declared in `RDBase.lua`. Its argument names are extracted from the pinned source; parameter and return types have not yet been reviewed.

### Upstream source comment

```text
创建效果: 这张卡不用某个效果不能特殊召唤
```

## Parameters

- `card` `any`: Type and behavior are not yet reviewed; see the source.
- `filter` `any`: Type and behavior are not yet reviewed; see the source.

## Returns

- `any`: Return contract has not been reviewed; inspect the source below.

## Source

`Rush/Utilities/RDBase.lua:103`

```lua
function RushDuel.OnlySpecialSummonByEffect(card, filter)
    local e1 = Effect.CreateEffect(card)
    e1:SetType(EFFECT_TYPE_SINGLE)
    e1:SetCode(EFFECT_SPSUMMON_CONDITION)
    e1:SetProperty(EFFECT_FLAG_CANNOT_DISABLE + EFFECT_FLAG_UNCOPYABLE)
    e1:SetValue(function (e, se, sp, st)
        return se and filter(e, se, sp, st)
    end)
    card:RegisterEffect(e1)
    return e1
end
```
