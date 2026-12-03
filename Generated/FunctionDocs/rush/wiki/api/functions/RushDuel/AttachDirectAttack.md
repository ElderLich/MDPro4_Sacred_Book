# RushDuel.AttachDirectAttack

Alias: `RD.AttachDirectAttack`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.AttachDirectAttack(e, card, desc, reset, forced)
```

## Description

Registers and returns an effect allowing card to attack the opponent directly until reset.

### Upstream source comment

```text
赋予: 直接攻击
```


## Source

[`Rush/Utilities/RDAttach.lua:18`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDAttach.lua#L18)

```lua
function RushDuel.AttachDirectAttack(e, card, desc, reset, forced)
    return RushDuel.CreateSingleEffect(e, desc, card, EFFECT_DIRECT_ATTACK, nil, reset, forced)
end
```
