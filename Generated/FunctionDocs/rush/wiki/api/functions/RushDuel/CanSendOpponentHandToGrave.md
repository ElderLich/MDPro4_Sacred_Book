# RushDuel.CanSendOpponentHandToGrave

Alias: `RD.CanSendOpponentHandToGrave`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.CanSendOpponentHandToGrave(desc, tp, hint, min, max, break_effect)
```

## Description

Offers tp the option to send random cards from the opponent's hand to the GY. If accepted, delegates the quantity choice and optionally breaks the effect first. Returns the moved count or zero.

### Upstream source comment

```text
可选操作: 随机选对方的手卡送去墓地
```


## Source

[`Rush/Utilities/RDAction.lua:341`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDAction.lua#L341)

```lua
function RushDuel.CanSendOpponentHandToGrave(desc, tp, hint, min, max, break_effect)
    local g = Duel.GetFieldGroup(tp, 0, LOCATION_HAND)
    local ct = #g
    if ct > 0 and Duel.SelectYesNo(tp, desc) then
        if break_effect then
            Duel.BreakEffect()
        end
        return RushDuel.SendOpponentHandToGrave(tp, hint, min, max)
    end
    return 0
end
```
