# RushDuel.RitualToDeck

Alias: `RD.RitualToDeck`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.RitualToDeck(tp, mat)
```

## Description

Reveals face-down Ritual Materials to the opponent, then returns the selected group using the Deck shuffle sequence with the effect, material and Ritual reasons.

### Upstream source comment

```text
素材去向: 卡组
```


## Source

[`Rush/Utilities/RDRitual.lua:481`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDRitual.lua#L481)

```lua
function RushDuel.RitualToDeck(tp, mat)
    local g = mat:Filter(Card.IsFacedown, nil)
    if #g > 0 then
        Duel.ConfirmCards(1 - tp, g)
    end
    Duel.SendtoDeck(mat, nil, SEQ_DECKSHUFFLE, REASON_EFFECT + REASON_MATERIAL + REASON_RITUAL)
end
```

## Used By

[Explore 2 Rush card scripts referencing `RushDuel.RitualToDeck`](/tools/script-explorer?format=rush&mode=code&q=RushDuel.RitualToDeck).

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| The Eternal Land -Spectrika- | `120300052` | [Rush/Scripts/c120300052.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120300052.lua) | 1 |
| Endless Partner | `120300050` | [Rush/Scripts/c120300050.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120300050.lua) | 1 |

## Script Examples

### The Eternal Land -Spectrika- (`120300052`)

Source: [Rush/Scripts/c120300052.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120300052.lua)

```lua
end
function cm.operation(e,te,tp,tc,mat,sumtype)
	RD.RitualToDeck(tp,mat)
end
```

### Endless Partner (`120300050`)

Source: [Rush/Scripts/c120300050.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120300050.lua)

```lua
function cm.initial_effect(c)
	--Activate
	local e1=RD.CreateRitualEffect(c,RITUAL_CURRENT_LEVEL_EQUAL,cm.matfilter,cm.spfilter,nil,0,0,nil,RD.RitualToDeck,nil,cm.operation)
	e1:SetCategory(CATEGORY_SPECIAL_SUMMON)
	e1:SetType(EFFECT_TYPE_ACTIVATE)
```
