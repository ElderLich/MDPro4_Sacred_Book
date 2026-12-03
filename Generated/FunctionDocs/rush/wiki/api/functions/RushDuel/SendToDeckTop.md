# RushDuel.SendToDeckTop

Alias: `RD.SendToDeckTop`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.SendToDeckTop(target, effect, player, reason)
```

## Description

Filters out cards protected from the incoming effect, includes Maximum components, and lets player order the cards placed on top of the Deck. Returns the number moved.

### Upstream source comment

```text
操作: 返回卡组上面 (排序)
```


## Source

[`Rush/Utilities/RDAction.lua:386`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDAction.lua#L386)

```lua
function RushDuel.SendToDeckTop(target, effect, player, reason)
    local hints = Group.CreateGroup()
    local group = RushDuel.ToGroup(target):Filter(RushDuel.FilterToDeckTarget, nil, effect, player, reason, hints)
    local g = RushDuel.ToMaximunGroup(group)
    local tc = hints:GetFirst()
    if tc then
        Duel.Hint(HINT_CARD, 0, tc:GetOriginalCode())
    end
    if #g == 0 then
        return 0
    end
    local og, ct = RushDuel.SendToDeckSort(g, SEQ_DECKTOP, REASON_EFFECT, player)
    return ct
end
```
