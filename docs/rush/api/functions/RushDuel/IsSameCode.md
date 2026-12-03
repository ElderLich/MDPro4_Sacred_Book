# RushDuel.IsSameCode

Alias: `RD.IsSameCode`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.IsSameCode(card1, card2)
```

## Description

Returns whether card1 matches the current card code of card2, including name changes.

### Upstream source comment

```text
条件: 是否为同名卡
```


## Source

[`Rush/Utilities/RDLegend.lua:36`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDLegend.lua#L36)

```lua
function RushDuel.IsSameCode(card1, card2)
    return card1:IsCode(card2:GetCode())
end
```

## Used By

[Explore 6 Rush card scripts referencing `RushDuel.IsSameCode`](/tools/script-explorer?format=rush&mode=code&q=RushDuel.IsSameCode).

::: details Browse 6 matching cards

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| The Dragiastar | `120235035` | [Rush/Scripts/c120235035.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120235035.lua) | 2 |
| Back To The Fusion | `120235047` | [Rush/Scripts/c120235047.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120235047.lua) | 2 |
| Dragon Double-Doom | `120235060` | [Rush/Scripts/c120235060.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120235060.lua) | 1 |
| Sea Dragon Knight | `120199032` | [Rush/Scripts/c120199032.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120199032.lua) | 1 |
| The Copy | `120235046` | [Rush/Scripts/c120235046.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120235046.lua) | 1 |
| Bislasher | `120235048` | [Rush/Scripts/c120235048.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120235048.lua) | 1 |

:::

## Script Examples

### The Dragiastar (`120235035`)

Source: [Rush/Scripts/c120235035.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120235035.lua)

```lua
end
function cm.confilter2(c,tc)
	return c:IsType(TYPE_NORMAL) and RD.IsSameCode(c,tc)
end
function cm.check(g)
```

### Back To The Fusion (`120235047`)

Source: [Rush/Scripts/c120235047.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120235047.lua)

```lua
end
function cm.exfilter(c,tc)
	return c:IsType(TYPE_NORMAL) and RD.IsSameCode(c,tc)
end
function cm.check(g)
```

### Dragon Double-Doom (`120235060`)

Source: [Rush/Scripts/c120235060.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120235060.lua)

```lua
end
function cm.check(g)
	return g:GetCount()==2 and RD.IsSameCode(g:GetFirst(),g:GetNext())
end
function cm.condition(e,tp,eg,ep,ev,re,r,rp)
```
