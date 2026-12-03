# RushDuel.CanSelectAndSet

Alias: `RD.CanSelectAndSet`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.CanSelectAndSet(desc, filter, tp, s_range, o_range, min, max, expect, e, break_effect)
```

## Description

Offers an optional Set of matching Spells or Traps up to tp's available Spell &amp; Trap Zones. Returns the number Set or zero if declined.

### Upstream source comment

```text
可选操作: 选择魔法, 陷阱卡盖放
```


## Source

[`Rush/Utilities/RDAction.lua:196`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDAction.lua#L196)

```lua
function RushDuel.CanSelectAndSet(desc, filter, tp, s_range, o_range, min, max, expect, e, break_effect)
    local ct = RushDuel.GetSZoneCount(tp, max)
    if ct >= min then
        return RushDuel._private_action_can_select_match(desc, HINTMSG_SET, filter, tp, s_range, o_range, min, ct, expect, false, false, RushDuel._set_spell_trap, e, tp, break_effect)
    end
    return 0
end
```
