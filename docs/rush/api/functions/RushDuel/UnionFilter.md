# RushDuel.UnionFilter

Alias: `RD.UnionFilter`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.UnionFilter(target)
```

## Description

Builds the equip-limit predicate for the Union card. It accepts its current equip target. The supplied target argument is unused.


## Source

[`Rush/Utilities/RDUnion.lua:65`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDUnion.lua#L65)

```lua
function RushDuel.UnionFilter(target)
    return function(e, c)
        return e:GetHandler():GetEquipTarget() == c
    end
end
```

## Used By

The Rush library uses this helper inside [`RushDuel.RegisterUnionEffect`](/rush/api/functions/RushDuel/RegisterUnionEffect).

```lua
e2:SetValue(RushDuel.UnionFilter(filter))
```

[Read the call in RDUnion.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDUnion.lua#L29)
