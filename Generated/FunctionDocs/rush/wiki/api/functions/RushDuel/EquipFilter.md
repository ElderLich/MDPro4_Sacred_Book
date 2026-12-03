# RushDuel.EquipFilter

Alias: `RD.EquipFilter`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.EquipFilter(target)
```

## Description

Builds the equip-limit predicate. It accepts the existing equip target, or a candidate accepted by target(c, e, handlerPlayer, false). The final argument distinguishes this check from activation and selection.


## Source

[`Rush/Utilities/RDEquip.lua:52`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDEquip.lua#L52)

```lua
function RushDuel.EquipFilter(target)
    return function(e, c)
        return e:GetHandler():GetEquipTarget() == c or target(c, e, e:GetHandlerPlayer(), false)
    end
end
```
