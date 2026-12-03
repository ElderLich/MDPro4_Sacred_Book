# RushDuel.ValueDoubleTributeAll

Alias: `RD.ValueDoubleTributeAll`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.ValueDoubleTributeAll(ignore)
```

## Description

Builds an unconditional double-Tribute value callback. When a grant checker calls it with nil for the effect, it returns ignore and the value 1 to indicate unrestricted coverage.

### Upstream source comment

```text
效果值: 双重解放 全范围
```


## Source

[`Rush/Utilities/RDValue.lua:52`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDValue.lua#L52)

```lua
function RushDuel.ValueDoubleTributeAll(ignore)
    return function(e, c)
        if e == nil then
            return ignore, 1
        end
        return true
    end
end
```

## Used By

[Explore 4 Rush card scripts referencing `RushDuel.ValueDoubleTributeAll`](/tools/script-explorer?format=rush&mode=code&q=RushDuel.ValueDoubleTributeAll).

::: details Browse 4 matching cards

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Bikuribot | `120109043` | [Rush/Scripts/c120109043.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120109043.lua) | 1 |
| Furtunate Cat | `120246016` | [Rush/Scripts/c120246016.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120246016.lua) | 1 |
| Excutie Power Up! | `120208052` | [Rush/Scripts/c120208052.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120208052.lua) | 1 |
| Beast Swords - Tiger Sabre | `120228058` | [Rush/Scripts/c120228058.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120228058.lua) | 1 |

:::

## Script Examples

### Bikuribot (`120109043`)

Source: [Rush/Scripts/c120109043.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120109043.lua)

```lua
end
--Special Summon
cm.trival=RD.ValueDoubleTributeAll()
function cm.spfilter(c,e,tp)
	return c:IsLevel(7) and RD.IsCanBeSpecialSummoned(c,e,tp,POS_FACEUP)
```

### Furtunate Cat (`120246016`)

Source: [Rush/Scripts/c120246016.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120246016.lua)

```lua
end
--Discard Deck
cm.trival=RD.ValueDoubleTributeAll()
function cm.spfilter(c,e,tp)
	return c:IsCode(list[1]) and RD.IsCanBeSpecialSummoned(c,e,tp,POS_FACEUP)
```

### Excutie Power Up! (`120208052`)

Source: [Rush/Scripts/c120208052.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120208052.lua)

```lua
end
--Activate
cm.trival=RD.ValueDoubleTributeAll()
function cm.filter(c)
	return c:IsFaceup() and RD.IsCanAttachDoubleTribute(c,cm.trival)
```
