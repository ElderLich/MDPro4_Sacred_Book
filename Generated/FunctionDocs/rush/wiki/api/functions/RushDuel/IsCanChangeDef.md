# RushDuel.IsCanChangeDef

Alias: `RD.IsCanChangeDef`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.IsCanChangeDef(card)
```

## Description

Accepts a monster with current DEF of at least zero outside Maximum Mode. RD.AttachAtkDef uses this to decide whether to register the DEF modifier.

### Upstream source comment

```text
条件: 可否改变守备力
```


## Source

[`Rush/Utilities/RDCondition.lua:107`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCondition.lua#L107)

```lua
function RushDuel.IsCanChangeDef(card)
    return card:IsDefenseAbove(0) and not RushDuel.IsMaximumMode(card)
end
```
