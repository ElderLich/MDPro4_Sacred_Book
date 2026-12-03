# RushDuel.AttachIndesCount

Alias: `RD.AttachIndesCount`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.AttachIndesCount(e, card, count, value, desc, reset, forced)
```

## Description

Registers destruction protection with count uses. The supplied value determines which destruction attempts qualify. Returns the count-limited effect.

### Upstream source comment

```text
赋予: 战斗, 效果破坏抗性 (有次数限制)
```


## Source

[`Rush/Utilities/RDAttach.lua:85`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDAttach.lua#L85)

```lua
function RushDuel.AttachIndesCount(e, card, count, value, desc, reset, forced)
    local e1 = RushDuel.CreateSingleEffect(e, desc, card, EFFECT_INDESTRUCTABLE_COUNT, value, reset, forced)
    e1:SetCountLimit(count)
    return e1
end
```
