# RushDuel.AttachBattleIndes

Alias: `RD.AttachBattleIndes`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.AttachBattleIndes(e, card, value, desc, reset, forced)
```

## Description

Registers and returns battle-destruction protection for card. The supplied value determines when it applies.

### Upstream source comment

```text
赋予: 效果战斗抗性
```


## Source

[`Rush/Utilities/RDAttach.lua:75`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDAttach.lua#L75)

```lua
function RushDuel.AttachBattleIndes(e, card, value, desc, reset, forced)
    return RushDuel.CreateSingleEffect(e, desc, card, EFFECT_INDESTRUCTABLE_BATTLE, value, reset, forced)
end
```
