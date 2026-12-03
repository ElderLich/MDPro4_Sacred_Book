# RushDuel.CostSendMZoneToHand

Alias: `RD.CostSendMZoneToHand`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.CostSendMZoneToHand(filter, min, max, except_self, set_label_before, set_object_before, set_label_after, set_object_after)
```

## Description

Builds a cost to return selected monsters from the player's Monster Zone to their owners' hands. A successful move confirms the operated group to the opponent and can populate the effect's label data.

### Upstream source comment

```text
代价: 让怪兽返回手卡
```


## Source

[`Rush/Utilities/RDCost.lua:491`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCost.lua#L491)

```lua
function RushDuel.CostSendMZoneToHand(filter, min, max, except_self, set_label_before, set_object_before,
    set_label_after, set_object_after)
    return RushDuel.CostSendMatchToHand(filter, LOCATION_MZONE, min, max, except_self, false, true, set_label_before,
        set_object_before, set_label_after, set_object_after)
end
```
