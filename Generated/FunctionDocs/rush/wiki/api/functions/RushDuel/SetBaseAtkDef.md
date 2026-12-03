# RushDuel.SetBaseAtkDef

Alias: `RD.SetBaseAtkDef`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.SetBaseAtkDef(e, card, atk, def, reset, forced)
```

## Description

Sets the supplied base ATK and DEF values independently. Omit a stat to leave it alone. The DEF change also requires a card whose DEF can change.

### Upstream source comment

```text
赋予: 变更原本攻守
```


## Source

[`Rush/Utilities/RDAttach.lua:202`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDAttach.lua#L202)

```lua
function RushDuel.SetBaseAtkDef(e, card, atk, def, reset, forced)
    if atk ~= nil then
        RushDuel.CreateSingleEffect(e, nil, card, EFFECT_SET_BASE_ATTACK, atk, reset, forced)
    end
    if def ~= nil and RushDuel.IsCanChangeDef(card) then
        RushDuel.CreateSingleEffect(e, nil, card, EFFECT_SET_BASE_DEFENSE, def, reset, forced)
    end
end
```
