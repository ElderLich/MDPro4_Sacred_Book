# RushDuel.IsNormalSpell

Alias: `RD.IsNormalSpell`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.IsNormalSpell(card)
```

## Description

Accepts an exact current type of TYPE_SPELL or TYPE_SPELL + TYPE_LEGEND. A Spell carrying another subtype, such as a Field Spell, fails.

### Upstream source comment

```text
条件: 卡片是通常魔法卡
```


## Source

[`Rush/Utilities/RDCondition.lua:5`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCondition.lua#L5)

```lua
function RushDuel.IsNormalSpell(card)
    return card:GetType()==TYPE_SPELL or card:GetType()==TYPE_SPELL+TYPE_LEGEND
end
```
