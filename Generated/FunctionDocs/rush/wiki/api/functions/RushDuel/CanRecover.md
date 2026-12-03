# RushDuel.CanRecover

Alias: `RD.CanRecover`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.CanRecover(desc, player, recover, break_effect)
```

## Description

Offers player the choice to recover a positive amount of LP by effect. An optional break occurs before recovery. Returns the recovery result or zero if declined.

### Upstream source comment

```text
可选操作: 回复
```


## Source

[`Rush/Utilities/RDAction.lua:606`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDAction.lua#L606)

```lua
function RushDuel.CanRecover(desc, player, recover, break_effect)
    if recover > 0 and Duel.SelectYesNo(player, desc) then
        if break_effect then
            Duel.BreakEffect()
        end
        return Duel.Recover(player, recover, REASON_EFFECT)
    end
    return 0
end
```
