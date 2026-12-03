# RushDuel.CreateCannotActivateSameCodeEffect

Alias: `RD.CreateCannotActivateSameCodeEffect`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.CreateCannotActivateSameCodeEffect(e, desc, flag, player, code)
```

## Description

Stops player from activating effects of cards currently named code for the rest of the turn. Returns the restriction on the first call, or nil if that player's flag is already set.

### Upstream source comment

```text
创建限制: 这个回合，自己不能把「卡名」的效果发动
```


## Source

[`Rush/Utilities/RDLimit.lua:346`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDLimit.lua#L346)

```lua
function RushDuel.CreateCannotActivateSameCodeEffect(e, desc, flag, player, code)
	if Duel.GetFlagEffect(player, flag) ~= 0 then
        return nil
    end
    local e1 = RushDuel.CreateCannotActivateMix(e, desc, player, 1, 0, RESET_PHASE + PHASE_END,
        function(e, re, tp)
	        return re:GetHandler():IsCode(code)
        end)
	Duel.RegisterFlagEffect(player, flag, RESET_PHASE + PHASE_END, 0, 1)
    return e1
end
```
