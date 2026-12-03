# RushDuel.SelectGroupAndSet

Alias: `RD.SelectGroupAndSet`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.SelectGroupAndSet(filter, check, tp, s_range, o_range, min, max, expect, e, break_effect)
```

## Description

Sets a subgroup of matching Spells or Traps that meets check and fits tp's available Spell &amp; Trap Zones. Returns the number Set.

### Upstream source comment

```text
操作: 选择魔法, 陷阱卡盖放 (子卡片组)
```


## Source

[`Rush/Utilities/RDAction.lua:204`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDAction.lua#L204)

```lua
function RushDuel.SelectGroupAndSet(filter, check, tp, s_range, o_range, min, max, expect, e, break_effect)
    local ct = RushDuel.GetSZoneCount(tp, max)
    if ct >= min then
        return RushDuel._private_action_select_group(HINTMSG_SET, filter, check, tp, s_range, o_range, min, ct, expect, false, false, RushDuel._set_spell_trap, e, tp, break_effect)
    end
    return 0
end
```
