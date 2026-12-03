# RushDuel.AttachPierce

Alias: `RD.AttachPierce`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.AttachPierce(e, card, desc, reset, forced)
```

## Description

Registers and returns an effect that lets card inflict piercing battle damage when it attacks a Defense Position monster.

### Upstream source comment

```text
赋予: 贯通
```


## Source

[`Rush/Utilities/RDAttach.lua:22`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDAttach.lua#L22)

```lua
function RushDuel.AttachPierce(e, card, desc, reset, forced)
    return RushDuel.CreateSingleEffect(e, desc, card, EFFECT_PIERCE, nil, reset, forced)
end
```
