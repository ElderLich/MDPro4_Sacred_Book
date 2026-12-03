# RushDuel.AttachCannotToDeckEffect

Alias: `RD.AttachCannotToDeckEffect`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.AttachCannotToDeckEffect(e, card, value, desc, reset, forced)
```

## Description

Grants card protection checked by Rush effects that would return it to the Deck or Extra Deck. A value of 1 blocks the move and a callback can restrict which effects it blocks. Returns the registered protection.

### Upstream source comment

```text
赋予: 不会因效果回到手卡
```


## Source

[`Rush/Utilities/RDAttach.lua:95`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDAttach.lua#L95)

```lua
function RushDuel.AttachCannotToDeckEffect(e, card, value, desc, reset, forced)
    return RushDuel.CreateSingleEffect(e, desc, card, EFFECT_CANNOT_TO_DECK_EFFECT, value, reset, forced)
end
```
