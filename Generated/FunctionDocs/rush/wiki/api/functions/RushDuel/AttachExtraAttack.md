# RushDuel.AttachExtraAttack

Alias: `RD.AttachExtraAttack`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.AttachExtraAttack(e, card, value, desc, reset, forced)
```

## Description

Grants value additional attacks to card and returns the registered effect. Set reset to define how long the grant lasts.

### Upstream source comment

```text
赋予: 多次攻击
```


## Source

[`Rush/Utilities/RDAttach.lua:26`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDAttach.lua#L26)

```lua
function RushDuel.AttachExtraAttack(e, card, value, desc, reset, forced)
    return RushDuel.CreateSingleEffect(e, desc, card, EFFECT_EXTRA_ATTACK, value, reset, forced)
end
```
