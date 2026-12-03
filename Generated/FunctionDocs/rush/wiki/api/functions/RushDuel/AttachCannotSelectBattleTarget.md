# RushDuel.AttachCannotSelectBattleTarget

Alias: `RD.AttachCannotSelectBattleTarget`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.AttachCannotSelectBattleTarget(e, card, value, desc, reset, forced)
```

## Description

Registers and returns a restriction on card's choice of attack targets. The value callback identifies the monsters it cannot attack.

### Upstream source comment

```text
赋予: 不能选择攻击目标
```


## Source

[`Rush/Utilities/RDAttach.lua:178`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDAttach.lua#L178)

```lua
function RushDuel.AttachCannotSelectBattleTarget(e, card, value, desc, reset, forced)
    return RushDuel.CreateSingleEffect(e, desc, card, EFFECT_CANNOT_SELECT_BATTLE_TARGET, value, reset, forced)
end
```
