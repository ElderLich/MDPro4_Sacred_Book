# RushDuel.SelectAndSet

Alias: `RD.SelectAndSet`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.SelectAndSet(filter, tp, s_range, o_range, min, max, expect, e, break_effect)
```

## Description

Sets selected Spells or Traps up to tp's available Spell &amp; Trap Zones. A selection entirely from hand stays hidden. Returns the number Set.

### Upstream source comment

```text
操作: 选择魔法, 陷阱卡盖放
```


## Source

[`Rush/Utilities/RDAction.lua:188`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDAction.lua#L188)

```lua
function RushDuel.SelectAndSet(filter, tp, s_range, o_range, min, max, expect, e, break_effect)
    local ct = RushDuel.GetSZoneCount(tp, max)
    if ct >= min then
        return RushDuel._private_action_select_match(HINTMSG_SET, filter, tp, s_range, o_range, min, ct, expect, false, false, RushDuel._set_spell_trap, e, tp, break_effect)
    end
    return 0
end
```
