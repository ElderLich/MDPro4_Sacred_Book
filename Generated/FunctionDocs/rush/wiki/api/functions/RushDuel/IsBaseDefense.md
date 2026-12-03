# RushDuel.IsBaseDefense

Alias: `RD.IsBaseDefense`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.IsBaseDefense(card, def)
```

## Description

Tests GetBaseDefense() for exact equality with def and excludes monsters in Maximum Mode. Use it when the effect specifies base DEF.

### Upstream source comment

```text
条件: 原本守备力为 def
```


## Source

[`Rush/Utilities/RDCondition.lua:103`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCondition.lua#L103)

```lua
function RushDuel.IsBaseDefense(card, def)
    return card:GetBaseDefense() == def and not RushDuel.IsMaximumMode(card)
end
```
