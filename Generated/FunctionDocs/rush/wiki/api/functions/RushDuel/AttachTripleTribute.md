# RushDuel.AttachTripleTribute

Alias: `RD.AttachTripleTribute`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.AttachTripleTribute(e, card, value, desc1, desc2, reset, forced)
```

## Description

Gives card the triple-Tribute effect and creates the matching Tribute Summon procedure. Both use the supplied reset and are returned in that order.

### Upstream source comment

```text
赋予: 三重解放
```


## Source

[`Rush/Utilities/RDAttach.lua:46`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDAttach.lua#L46)

```lua
function RushDuel.AttachTripleTribute(e, card, value, desc1, desc2, reset, forced)
    local e1 = RushDuel.CreateSingleEffect(e, desc1, card, EFFECT_TRIPLE_TRIBUTE, value, reset, forced)
    local e2 = RushDuel.CreateTripleTribute(e:GetHandler(), card, desc2, value, forced)
    e2:SetReset(reset)
    return e1, e2
end
```
