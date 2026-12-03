# RushDuel.AttachDoubleTribute

Alias: `RD.AttachDoubleTribute`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.AttachDoubleTribute(e, card, value, desc, reset, forced)
```

## Description

Lets card count as two Tributes for a Tribute Summon that satisfies value. Returns the registered effect.

### Upstream source comment

```text
赋予: 双重解放
```


## Source

[`Rush/Utilities/RDAttach.lua:42`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDAttach.lua#L42)

```lua
function RushDuel.AttachDoubleTribute(e, card, value, desc, reset, forced)
    return RushDuel.CreateSingleEffect(e, desc, card, EFFECT_DOUBLE_TRIBUTE, value, reset, forced)
end
```
