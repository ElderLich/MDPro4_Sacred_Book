# RushDuel.CanSelectGroupAndSet

Alias: `RD.CanSelectGroupAndSet`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.CanSelectGroupAndSet(desc, filter, check, tp, s_range, o_range, min, max, expect, e, break_effect)
```

## Description

Offers an optional Set only if a subgroup satisfies check and fits the available Spell &amp; Trap Zones. Returns the number Set, including zero when declined.

### Upstream source comment

```text
可选操作: 选择魔法, 陷阱卡盖放 (子卡片组)
```


## Source

[`Rush/Utilities/RDAction.lua:212`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDAction.lua#L212)

```lua
function RushDuel.CanSelectGroupAndSet(desc, filter, check, tp, s_range, o_range, min, max, expect, e, break_effect)
    local ct = RushDuel.GetSZoneCount(tp, max)
    if ct >= min then
        return RushDuel._private_action_can_select_group(desc, HINTMSG_SET, filter, check, tp, s_range, o_range, min, ct, expect, false, false, RushDuel._set_spell_trap, e, tp, break_effect)
    end
    return 0
end
```
