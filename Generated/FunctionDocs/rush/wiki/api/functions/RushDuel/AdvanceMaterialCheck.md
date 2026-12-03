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
