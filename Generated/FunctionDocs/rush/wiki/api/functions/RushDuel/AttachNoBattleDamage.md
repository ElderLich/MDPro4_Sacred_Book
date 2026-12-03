# RushDuel.AttachNoBattleDamage

Alias: `RD.AttachNoBattleDamage`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.AttachNoBattleDamage(e, card, desc, reset, forced)
```

## Description

Prevents battle damage to both players in card's battles. Returns the effect protecting its controller and the effect preventing it from inflicting battle damage.

### Upstream source comment

```text
赋予: 战斗不会让双方受到伤害
```


## Source

[`Rush/Utilities/RDAttach.lua:104`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDAttach.lua#L104)

```lua
function RushDuel.AttachNoBattleDamage(e, card, desc, reset, forced)
    local e1 =  RushDuel.CreateSingleEffect(e, desc, card, EFFECT_AVOID_BATTLE_DAMAGE, 1, reset, forced)
    local e2 =  RushDuel.CreateSingleEffect(e, desc, card, EFFECT_NO_BATTLE_DAMAGE, 1, reset, forced)
    return e1, e2
end
```
