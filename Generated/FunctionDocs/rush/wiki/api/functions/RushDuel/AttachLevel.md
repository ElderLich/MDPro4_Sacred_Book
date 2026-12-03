# RushDuel.AttachLevel

Alias: `RD.AttachLevel`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.AttachLevel(e, card, level, reset, forced)
```

## Description

Registers and returns a Level modifier on card. A positive level increases its current Level and a negative one lowers it until reset.

### Upstream source comment

```text
赋予: 等级升降
```


## Source

[`Rush/Utilities/RDAttach.lua:14`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDAttach.lua#L14)

```lua
function RushDuel.AttachLevel(e, card, level, reset, forced)
    return RushDuel.CreateSingleEffect(e, nil, card, EFFECT_UPDATE_LEVEL, level, reset, forced)
end
```
