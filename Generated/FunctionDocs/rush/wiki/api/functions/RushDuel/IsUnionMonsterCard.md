# RushDuel.IsUnionMonsterCard

Alias: `RD.IsUnionMonsterCard`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.IsUnionMonsterCard(card)
```

## Description

Checks the Union bit in the card's original type. Use this when the requirement refers to a printed Union monster card even if its current type has changed.

### Upstream source comment

```text
条件: 卡片是同盟怪兽卡
```


## Source

[`Rush/Utilities/RDCondition.lua:9`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCondition.lua#L9)

```lua
function RushDuel.IsUnionMonsterCard(card)
    return card:GetOriginalType()&TYPE_UNION==TYPE_UNION
end
```
