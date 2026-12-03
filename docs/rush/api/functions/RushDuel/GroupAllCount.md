# RushDuel.GroupAllCount

Alias: `RD.GroupAllCount`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.GroupAllCount(group, filter, count, ...)
```

## Description

Returns true only if the Group contains exactly count cards and every member satisfies filter. Extra arguments are passed to the filter after each Card.

### Upstream source comment

```text
条件: 卡片组全部满足条件与数量
```


## Source

[`Rush/Utilities/RDCondition.lua:431`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCondition.lua#L431)

```lua
function RushDuel.GroupAllCount(group, filter, count, ...)
    return group:GetCount() == count and group:FilterCount(filter, nil, ...) == count
end
```

## Used By

The Rush card-script index contains no direct reference to `RushDuel.GroupAllCount`.
