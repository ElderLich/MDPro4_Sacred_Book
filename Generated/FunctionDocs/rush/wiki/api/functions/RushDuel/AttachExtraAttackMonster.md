# RushDuel.AttachExtraAttackMonster

Alias: `RD.AttachExtraAttackMonster`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.AttachExtraAttackMonster(e, card, value, desc, reset, forced)
```

## Description

Grants card additional attacks against monsters. The value controls how many extra monster attacks are available. Returns the registered effect.

### Upstream source comment

```text
赋予: 多次攻击 (怪兽限定)
```


## Source

[`Rush/Utilities/RDAttach.lua:30`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDAttach.lua#L30)

```lua
function RushDuel.AttachExtraAttackMonster(e, card, value, desc, reset, forced)
    return RushDuel.CreateSingleEffect(e, desc, card, EFFECT_EXTRA_ATTACK_MONSTER, value, reset, forced)
end
```
