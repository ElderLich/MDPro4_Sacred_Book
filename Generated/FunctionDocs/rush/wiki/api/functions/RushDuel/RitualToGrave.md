# RushDuel.RitualToGrave

Alias: `RD.RitualToGrave`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.RitualToGrave(tp, mat)
```

## Description

Sends the selected group to the GY with the effect, material and Ritual reasons. This is the default material movement in CreateRitualEffect.

### Upstream source comment

```text
素材去向: 墓地
```


## Source

[`Rush/Utilities/RDRitual.lua:477`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDRitual.lua#L477)

```lua
function RushDuel.RitualToGrave(tp, mat)
    Duel.SendtoGrave(mat, REASON_EFFECT + REASON_MATERIAL + REASON_RITUAL)
end
```
