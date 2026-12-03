# RushDuel.ConditionFlipMainPhase

Alias: `RD.ConditionFlipMainPhase`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.ConditionFlipMainPhase(e)
```

## Description

Effect-condition callback that checks FLAG_FLIP_MAIN_PHASE on the effect handler. Register it with SetCondition to require a flip during the current Main Phase.

### Upstream source comment

```text
通用条件: 这张卡反转的自己主要阶段
```


## Source

[`Rush/Utilities/RDCondition.lua:444`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCondition.lua#L444)

```lua
function RushDuel.ConditionFlipMainPhase(e)
	return RushDuel.IsFlipMainPhase(e:GetHandler())
end
```
