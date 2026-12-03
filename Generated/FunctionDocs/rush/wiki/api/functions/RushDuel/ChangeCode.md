# RushDuel.ChangeCode

Alias: `RD.ChangeCode`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.ChangeCode(e, card, code, reset, forced)
```

## Description

Registers and returns an effect that treats card's current name as the card identified by code until reset.

### Upstream source comment

```text
赋予: 改变卡名
```


## Source

[`Rush/Utilities/RDAttach.lua:234`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDAttach.lua#L234)

```lua
function RushDuel.ChangeCode(e, card, code, reset, forced)
    return RushDuel.CreateSingleEffect(e, nil, card, EFFECT_CHANGE_CODE, code, reset, forced)
end
```
