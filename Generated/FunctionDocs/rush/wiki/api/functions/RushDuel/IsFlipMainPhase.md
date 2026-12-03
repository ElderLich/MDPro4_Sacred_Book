# RushDuel.IsFlipMainPhase

Alias: `RD.IsFlipMainPhase`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.IsFlipMainPhase(card)
```

## Description

Tests the card's FLAG_FLIP_MAIN_PHASE marker. The Rush bootstrap sets it on a flip in a Main Phase and clears it at the phase boundary.

### Upstream source comment

```text
条件: 这张卡反转的自己主要阶段
```


## Source

[`Rush/Utilities/RDCondition.lua:52`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCondition.lua#L52)

```lua
function RushDuel.IsFlipMainPhase(card)
    return card:GetFlagEffect(FLAG_FLIP_MAIN_PHASE) ~= 0
end
```
