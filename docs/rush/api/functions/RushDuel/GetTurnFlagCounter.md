# RushDuel.GetTurnFlagCounter

Alias: `RD.GetTurnFlagCounter`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.GetTurnFlagCounter(player, code)
```

## Description

Reads the count stored in the player's flag label for code and returns zero if no count has been recorded.

### Upstream source comment

```text
获取以回合为基础的标记计数器
```


## Source

[`Rush/Utilities/RDFunction.lua:261`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDFunction.lua#L261)

```lua
function RushDuel.GetTurnFlagCounter(player, code)
    local counter = Duel.GetFlagEffectLabel(player, code)
    if not counter then
        return 0
    else
        return counter
    end
end
```

## Used By

[Explore 1 Rush card script referencing `RushDuel.GetTurnFlagCounter`](/tools/script-explorer?format=rush&mode=code&q=RushDuel.GetTurnFlagCounter).

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| [Red-Eyes Mars Dragon](/examples/rush-cards/120306034) | `120306034` | [Rush/Scripts/c120306034.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120306034.lua) | 1 |

## Script Examples

### Red-Eyes Mars Dragon (`120306034`)

Source: [Rush/Scripts/c120306034.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120306034.lua)

```lua
end
function cm.aclimit(e,re,tp)
	if RD.GetTurnFlagCounter(tp,m)<2 then return false end
	local tc=re:GetHandler()
	return re:IsHasType(EFFECT_TYPE_ACTIVATE) and tc:IsCode(list[2])
```
