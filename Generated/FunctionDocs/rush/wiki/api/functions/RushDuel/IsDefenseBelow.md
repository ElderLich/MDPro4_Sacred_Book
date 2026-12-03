# RushDuel.IsDefenseBelow

Alias: `RD.IsDefenseBelow`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.IsDefenseBelow(card, def)
```

## Description

Requires the core's inclusive current-DEF upper bound and excludes monsters in Maximum Mode. A card with exactly the specified DEF can pass.

### Upstream source comment

```text
条件: 守备力在 def 以下
```


## Source

[`Rush/Utilities/RDCondition.lua:99`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCondition.lua#L99)

```lua
function RushDuel.IsDefenseBelow(card, def)
    return card:IsDefenseBelow(def) and not RushDuel.IsMaximumMode(card)
end
```
