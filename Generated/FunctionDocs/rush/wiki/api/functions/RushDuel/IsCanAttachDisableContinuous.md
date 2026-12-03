# RushDuel.IsCanAttachDisableContinuous

Alias: `RD.IsCanAttachDisableContinuous`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.IsCanAttachDisableContinuous(card)
```

## Description

Requires a recorded continuous effect on the card or its Maximum pieces and the absence of EFFECT_DISABLE on the card. A card without a recorded effect can yield nil.

### Upstream source comment

```text
条件: 可否赋予效果 - 永续效果无效化
```


## Source

[`Rush/Utilities/RDCondition.lua:350`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCondition.lua#L350)

```lua
function RushDuel.IsCanAttachDisableContinuous(card)
    return RushDuel.IsHasContinuousEffect(card) and not card:IsHasEffect(EFFECT_DISABLE)
end
```
