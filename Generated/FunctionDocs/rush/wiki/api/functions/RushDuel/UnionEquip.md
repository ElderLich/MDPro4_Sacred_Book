# RushDuel.UnionEquip

Alias: `RD.UnionEquip`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.UnionEquip(tp, c, ec)
```

## Description

Equips ec to c for player tp. On success, grants ec EFFECT_UNION_STATUS until a standard reset and returns true. Returns false if either card is missing or the equip fails.

### Upstream source comment

```text
进行同盟装备
```


## Source

[`Rush/Utilities/RDUnion.lua:84`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDUnion.lua#L84)

```lua
function RushDuel.UnionEquip(tp, c, ec)
    if c and ec and Duel.Equip(tp, ec, c) then
        local e1 = Effect.CreateEffect(ec)
        e1:SetType(EFFECT_TYPE_SINGLE)
        e1:SetCode(EFFECT_UNION_STATUS)
        e1:SetProperty(EFFECT_FLAG_CANNOT_DISABLE)
        e1:SetReset(RESET_EVENT+RESETS_STANDARD)
        ec:RegisterEffect(e1)
        return true
    end
    return false
end
```
