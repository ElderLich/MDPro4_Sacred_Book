# RushDuel.AttachCannotBeRitualMaterial

Alias: `RD.AttachCannotBeRitualMaterial`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.AttachCannotBeRitualMaterial(e, card, value, desc, reset, forced)
```

## Description

Adds the Rush Ritual Material restriction checked by the Ritual helpers. Returns the registered effect with the supplied value and reset.

### Upstream source comment

```text
赋予: 不能作为仪式术召唤的素材
```


## Source

[`Rush/Utilities/RDAttach.lua:190`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDAttach.lua#L190)

```lua
function RushDuel.AttachCannotBeRitualMaterial(e, card, value, desc, reset, forced)
    return RushDuel.CreateSingleEffect(e, desc, card, EFFECT_CANNOT_BE_RITUAL_MATERIAL, value, reset, forced)
end
```
