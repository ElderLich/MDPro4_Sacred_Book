# RushDuel.SwapAtkDef

Alias: `RD.SwapAtkDef`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.SwapAtkDef(e, card, reset, forced)
```

## Description

Reads card's current ATK and DEF before applying either change, then sets each as the other's final value until reset. Requires a card whose DEF can change.

### Upstream source comment

```text
赋予: 交换当前攻守
```


## Source

[`Rush/Utilities/RDAttach.lua:217`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDAttach.lua#L217)

```lua
function RushDuel.SwapAtkDef(e, card, reset, forced)
    if RushDuel.IsCanChangeDef(card) then
        local atk = card:GetAttack()
        local def = card:GetDefense()
        RushDuel.CreateSingleEffect(e, nil, card, EFFECT_SET_ATTACK_FINAL, def, reset, forced)
        RushDuel.CreateSingleEffect(e, nil, card, EFFECT_SET_DEFENSE_FINAL, atk, reset, forced)
    end
end
```

## Used By

The Rush card-script index contains no direct reference to `RushDuel.SwapAtkDef`.
