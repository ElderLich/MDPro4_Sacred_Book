# RushDuel.SelectGroupAndDoAction

Alias: `RD.SelectGroupAndDoAction`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.SelectGroupAndDoAction(hint, filter, check, tp, s_range, o_range, min, max, expect, action)
```

## Description

Filters the supplied locations, excluding expect, then asks tp to select a subgroup of the required size satisfying check. Returns action(selectedGroup), or zero if there is no selection.

### Upstream source comment

```text
操作: 选择子卡片组
```


## Source

[`Rush/Utilities/RDAction.lua:112`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDAction.lua#L112)

```lua
function RushDuel.SelectGroupAndDoAction(hint, filter, check, tp, s_range, o_range, min, max, expect, action)
    local hint_selection = RushDuel._private_is_include_public(s_range, o_range)
    return RushDuel._private_action_select_group(hint, filter, check, tp, s_range, o_range, min, max, expect, hint_selection, false, action)
end
```
