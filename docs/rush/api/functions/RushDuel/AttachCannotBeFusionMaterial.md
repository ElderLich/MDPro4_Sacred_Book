# RushDuel.AttachCannotBeFusionMaterial

Alias: `RD.AttachCannotBeFusionMaterial`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.AttachCannotBeFusionMaterial(e, card, value, desc, reset, forced)
```

## Description

Prevents the use of card as Fusion Material when value applies and returns the registered restriction.

### Upstream source comment

```text
赋予: 不能作为融合术召唤的素材
```


## Source

[`Rush/Utilities/RDAttach.lua:186`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDAttach.lua#L186)

```lua
function RushDuel.AttachCannotBeFusionMaterial(e, card, value, desc, reset, forced)
    return RushDuel.CreateSingleEffect(e, desc, card, EFFECT_CANNOT_BE_FUSION_MATERIAL, value, reset, forced)
end
```

## Used By

The Rush card-script index contains no direct reference to `RushDuel.AttachCannotBeFusionMaterial`.
