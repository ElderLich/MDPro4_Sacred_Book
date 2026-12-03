# RushDuel.AttachCannotAttack

Alias: `RD.AttachCannotAttack`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.AttachCannotAttack(e, card, desc, reset, forced)
```

## Description

Registers and returns an effect preventing card from attacking until reset.

### Upstream source comment

```text
赋予: 不能攻击
```


## Source

[`Rush/Utilities/RDAttach.lua:170`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDAttach.lua#L170)

```lua
function RushDuel.AttachCannotAttack(e, card, desc, reset, forced)
    return RushDuel.CreateSingleEffect(e, desc, card, EFFECT_CANNOT_ATTACK, nil, reset, forced)
end
```
