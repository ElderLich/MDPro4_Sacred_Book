# RushDuel.IsDefenseAbove

Alias: `RD.IsDefenseAbove`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.IsDefenseAbove(card, def)
```

## Description

Requires the core's inclusive current-DEF threshold and excludes monsters in Maximum Mode. A card at exactly the specified DEF qualifies if the core recognizes its DEF.

### Upstream source comment

```text
条件: 守备力在 def 以上
```


## Source

[`Rush/Utilities/RDCondition.lua:95`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCondition.lua#L95)

```lua
function RushDuel.IsDefenseAbove(card, def)
    return card:IsDefenseAbove(def) and not RushDuel.IsMaximumMode(card)
end
```
