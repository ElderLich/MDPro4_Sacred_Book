# RushDuel.SendToGraveAndExists

Alias: `RD.SendToGraveAndExists`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.SendToGraveAndExists(target, filter, count, expect)
```

## Description

Sends target and any attached Maximum components to the GY by effect. Returns true if cards moved and the operated Group satisfies the optional filter and count.

### Upstream source comment

```text
操作: 送去墓地
```


## Source

[`Rush/Utilities/RDAction.lua:299`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDAction.lua#L299)

```lua
function RushDuel.SendToGraveAndExists(target, filter, count, expect)
    local g = RushDuel.ToMaximunGroup(target)
    return Duel.SendtoGrave(g, REASON_EFFECT) ~= 0 and RushDuel.IsOperatedGroupExists(filter, count, expect)
end
```
