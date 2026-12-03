# RushDuel.AttachCannotTribute

Alias: `RD.AttachCannotTribute`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.AttachCannotTribute(e, card, value, desc, reset, forced)
```

## Description

Registers and returns an effect preventing card from being used as a Tribute for a Summon when value applies.

### Upstream source comment

```text
赋予: 不能用于上级召唤而解放
```


## Source

[`Rush/Utilities/RDAttach.lua:182`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDAttach.lua#L182)

```lua
function RushDuel.AttachCannotTribute(e, card, value, desc, reset, forced)
    return RushDuel.CreateSingleEffect(e, desc, card, EFFECT_UNRELEASABLE_SUM, value, reset, forced)
end
```
