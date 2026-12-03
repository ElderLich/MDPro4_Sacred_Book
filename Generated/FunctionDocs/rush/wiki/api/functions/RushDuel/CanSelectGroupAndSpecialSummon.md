# RushDuel.CanSelectGroupAndSpecialSummon

Alias: `RD.CanSelectGroupAndSpecialSummon`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.CanSelectGroupAndSpecialSummon(desc, filter, check, tp, s_range, o_range, min, max, expect, e, pos, break_effect, target_player)
```

## Description

Offers an optional Special Summon of a subgroup satisfying check. The receiving player's available Monster Zones limit its size. Returns the number Summoned or zero when declined.

### Upstream source comment

```text
可选操作: 选择怪兽特殊召唤 (子卡片组)
```


## Source

[`Rush/Utilities/RDAction.lua:149`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDAction.lua#L149)

```lua
function RushDuel.CanSelectGroupAndSpecialSummon(desc, filter, check, tp, s_range, o_range, min, max, expect, e, pos, break_effect, target_player)
    local ct = RushDuel.GetMZoneCount(target_player or tp, max)
    if ct >= min then
        return RushDuel._private_action_can_select_group(desc, HINTMSG_SPSUMMON, filter, check, tp, s_range, o_range, min, ct, expect, false, false, RushDuel._special_summon, e, tp, pos, break_effect,
            target_player)
    end
    return 0
end
```
