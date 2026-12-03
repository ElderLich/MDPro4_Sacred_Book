# RushDuel.AttachCannotDirectAttack

Alias: `RD.AttachCannotDirectAttack`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.AttachCannotDirectAttack(e, card, desc, reset, forced)
```

## Description

Registers and returns an effect preventing card from attacking directly until reset. It can still attack eligible monsters.

### Upstream source comment

```text
赋予: 不能直接攻击
```


## Source

[`Rush/Utilities/RDAttach.lua:174`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDAttach.lua#L174)

```lua
function RushDuel.AttachCannotDirectAttack(e, card, desc, reset, forced)
    return RushDuel.CreateSingleEffect(e, desc, card, EFFECT_CANNOT_DIRECT_ATTACK, nil, reset, forced)
end
```
