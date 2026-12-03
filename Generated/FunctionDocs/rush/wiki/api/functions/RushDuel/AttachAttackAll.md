# RushDuel.AttachAttackAll

Alias: `RD.AttachAttackAll`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.AttachAttackAll(e, card, value, desc, reset, forced)
```

## Description

Lets card attack each opposing monster up to the number allowed by value. Passing 1 grants one attack per monster. Returns the registered effect.

### Upstream source comment

```text
赋予: 全体攻击
```


## Source

[`Rush/Utilities/RDAttach.lua:34`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDAttach.lua#L34)

```lua
function RushDuel.AttachAttackAll(e, card, value, desc, reset, forced)
    return RushDuel.CreateSingleEffect(e, desc, card, EFFECT_ATTACK_ALL, value, reset, forced)
end
```
