# RushDuel.ChangeAttribute

Alias: `RD.ChangeAttribute`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.ChangeAttribute(e, card, attribute, reset, forced)
```

## Description

Registers and returns a change to card's Attribute using the supplied Attribute constant and reset.

### Upstream source comment

```text
赋予: 改变属性
```


## Source

[`Rush/Utilities/RDAttach.lua:226`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDAttach.lua#L226)

```lua
function RushDuel.ChangeAttribute(e, card, attribute, reset, forced)
    return RushDuel.CreateSingleEffect(e, nil, card, EFFECT_CHANGE_ATTRIBUTE, attribute, reset, forced)
end
```
