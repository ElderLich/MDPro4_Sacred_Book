# RushDuel.CopyCode

Alias: `RD.CopyCode`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.CopyCode(e, card, target, reset, forced)
```

## Description

Reads target's current code once and applies it as card's name until reset. Returns the name-change effect.

### Upstream source comment

```text
赋予: 复制卡名
```


## Source

[`Rush/Utilities/RDAttach.lua:238`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDAttach.lua#L238)

```lua
function RushDuel.CopyCode(e, card, target, reset, forced)
    local code = target:GetCode()
    return RushDuel.CreateSingleEffect(e, nil, card, EFFECT_CHANGE_CODE, code, reset, forced)
end
```
