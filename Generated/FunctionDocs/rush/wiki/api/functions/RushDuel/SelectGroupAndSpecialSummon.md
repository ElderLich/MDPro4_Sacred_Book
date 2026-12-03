# RushDuel.SelectGroupAndSpecialSummon

Alias: `RD.SelectGroupAndSpecialSummon`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.SelectGroupAndSpecialSummon(filter, check, tp, s_range, o_range, min, max, expect, e, pos, break_effect, target_player)
```

## Description

Special Summons a selected subgroup satisfying check in the supplied position. Caps the selection at the receiving player's available Monster Zones and returns the number Summoned.

### Upstream source comment

```text
操作: 选择怪兽特殊召唤 (子卡片组)
```


## Source

[`Rush/Utilities/RDAction.lua:140`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDAction.lua#L140)

```lua
function RushDuel.SelectGroupAndSpecialSummon(filter, check, tp, s_range, o_range, min, max, expect, e, pos, break_effect, target_player)
    local ct = RushDuel.GetMZoneCount(target_player or tp, max)
    if ct >= min then
        return RushDuel._private_action_select_group(HINTMSG_SPSUMMON, filter, check, tp, s_range, o_range, min, ct, expect, false, false, RushDuel._special_summon, e, tp, pos, break_effect,
            target_player)
    end
    return 0
end
```
