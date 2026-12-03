# RushDuel.AttachDisableContinuous

Alias: `RD.AttachDisableContinuous`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.AttachDisableContinuous(e, card, desc, reset, forced)
```

## Description

Registers and returns EFFECT_DISABLE on card to negate its continuous effects until reset.

### Upstream source comment

```text
赋予: 永续效果无效化
```


## Source

[`Rush/Utilities/RDAttach.lua:198`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDAttach.lua#L198)

```lua
function RushDuel.AttachDisableContinuous(e, card, desc, reset, forced)
    return RushDuel.CreateSingleEffect(e, desc, card, EFFECT_DISABLE, nil, reset, forced)
end
```
