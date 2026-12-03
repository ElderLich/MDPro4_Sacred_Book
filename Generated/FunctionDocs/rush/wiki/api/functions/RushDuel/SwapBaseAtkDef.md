# RushDuel.SwapBaseAtkDef

Alias: `RD.SwapBaseAtkDef`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.SwapBaseAtkDef(e, card, reset, forced)
```

## Description

Swaps card's base ATK and DEF until reset when the Rush DEF-change check allows it.

### Upstream source comment

```text
赋予: 交换原本攻守
```


## Source

[`Rush/Utilities/RDAttach.lua:211`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDAttach.lua#L211)

```lua
function RushDuel.SwapBaseAtkDef(e, card, reset, forced)
    if RushDuel.IsCanChangeDef(card) then
        RushDuel.CreateSingleEffect(e, nil, card, EFFECT_SWAP_BASE_AD, nil, reset, forced)
    end
end
```
