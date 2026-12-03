# RushDuel.IsCanAttachCannotTrigger

Alias: `RD.IsCanAttachCannotTrigger`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.IsCanAttachCannotTrigger(card)
```

## Description

Checks that the card currently lacks EFFECT_CANNOT_TRIGGER before a script grants an activation prohibition.

### Upstream source comment

```text
条件: 可否赋予效果 - 不能发动效果
```


## Source

[`Rush/Utilities/RDCondition.lua:354`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCondition.lua#L354)

```lua
function RushDuel.IsCanAttachCannotTrigger(card)
    return not card:IsHasEffect(EFFECT_CANNOT_TRIGGER)
end
```
