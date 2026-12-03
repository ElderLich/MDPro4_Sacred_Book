# RushDuel.IsHasAttachEffect

Alias: `RD.IsHasAttachEffect`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.IsHasAttachEffect(card, code)
```

## Description

Returns true if RD.GetAttachEffects finds an effect with the supplied code and the FLAG_ATTACH_EFFECT label on the card.

### Upstream source comment

```text
条件: 被赋予了效果
```


## Source

[`Rush/Utilities/RDCondition.lua:239`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCondition.lua#L239)

```lua
function RushDuel.IsHasAttachEffect(card, code)
    return #RushDuel.GetAttachEffects(card, code) ~= 0
end
```
