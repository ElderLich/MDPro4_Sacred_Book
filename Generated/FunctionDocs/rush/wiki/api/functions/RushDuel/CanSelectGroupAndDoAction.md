# RushDuel.CanSelectGroupAndDoAction

Alias: `RD.CanSelectGroupAndDoAction`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.CanSelectGroupAndDoAction(desc, hint, filter, check, tp, s_range, o_range, min, max, expect, action)
```

## Description

Offers tp an optional subgroup selection using desc. If the player selects a legal subgroup, returns action(selectedGroup). Otherwise returns zero.

### Upstream source comment

```text
可选操作: 选择子卡片组
```


## Source

[`Rush/Utilities/RDAction.lua:117`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDAction.lua#L117)

```lua
function RushDuel.CanSelectGroupAndDoAction(desc, hint, filter, check, tp, s_range, o_range, min, max, expect, action)
    local hint_selection = RushDuel._private_is_include_public(s_range, o_range)
    return RushDuel._private_action_can_select_group(desc, hint, filter, check, tp, s_range, o_range, min, max, expect, hint_selection, false, action)
end
```
