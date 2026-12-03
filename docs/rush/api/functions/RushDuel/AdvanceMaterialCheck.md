# RushDuel.AdvanceMaterialCheck

Alias: `RD.AdvanceMaterialCheck`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.AdvanceMaterialCheck(card, effect, getter)
```

## Description

Registers and returns an EFFECT_MATERIAL_CHECK that counts the selected Tributes using getter. Writes the weighted totals into the labels of the supplied effect so it can use them after the summon.

### Upstream source comment

```text
计算上级召唤时解放怪兽的合计值
```


## Source

[`Rush/Utilities/RDSummon.lua:247`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDSummon.lua#L247)

```lua
function RushDuel.AdvanceMaterialCheck(card, effect, getter)
    local e = Effect.CreateEffect(card)
    e:SetType(EFFECT_TYPE_SINGLE)
    e:SetCode(EFFECT_MATERIAL_CHECK)
    e:SetLabelObject(effect)
    e:SetValue(RushDuel.AdvanceMaterialCheckValue(getter))
    card:RegisterEffect(e)
    return e
end
```

## Used By

[Explore 5 Rush card scripts referencing `RushDuel.AdvanceMaterialCheck`](/tools/script-explorer?format=rush&mode=code&q=RushDuel.AdvanceMaterialCheck).

::: details Browse 5 matching cards

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Transam Prime Armor Nova | `120257008` | [Rush/Scripts/c120257008.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120257008.lua) | 1 |
| God Maju Garzett | `120261043` | [Rush/Scripts/c120261043.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120261043.lua) | 1 |
| Volcalize Ifrit | `120272004` | [Rush/Scripts/c120272004.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120272004.lua) | 1 |
| Maju Garzett | `120238004` | [Rush/Scripts/c120238004.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120238004.lua) | 1 |
| Great Maju Garzett | `120238019` | [Rush/Scripts/c120238019.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120238019.lua) | 1 |

:::

## Script Examples

### Transam Prime Armor Nova (`120257008`)

Source: [Rush/Scripts/c120257008.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120257008.lua)

```lua
	c:RegisterEffect(e2)
	--Material Check
	RD.AdvanceMaterialCheck(c,e2,cm.getter)
	--Continuous Effect
	RD.AddContinuousEffect(c,e1)
```

### God Maju Garzett (`120261043`)

Source: [Rush/Scripts/c120261043.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120261043.lua)

```lua
	c:RegisterEffect(e2)
	--Material Check
	RD.AdvanceMaterialCheck(c,e2,cm.getter)
	--Continuous Effect
	RD.AddContinuousEffect(c,e1)
```

### Volcalize Ifrit (`120272004`)

Source: [Rush/Scripts/c120272004.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120272004.lua)

```lua
	c:RegisterEffect(e1)
	--Material Check
	RD.AdvanceMaterialCheck(c,e1,cm.getter)
	--Continuous Effect
	RD.AddContinuousEffect(c,e1)
```
