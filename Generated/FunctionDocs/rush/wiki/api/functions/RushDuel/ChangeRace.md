# RushDuel.ChangeRace

Alias: `RD.ChangeRace`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.ChangeRace(e, card, race, reset, forced)
```

## Description

Registers and returns a change to card's monster Type using the supplied race constant and reset.

### Upstream source comment

```text
赋予: 改变种族
```


## Source

[`Rush/Utilities/RDAttach.lua:230`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDAttach.lua#L230)

```lua
function RushDuel.ChangeRace(e, card, race, reset, forced)
    return RushDuel.CreateSingleEffect(e, nil, card, EFFECT_CHANGE_RACE, race, reset, forced)
end
```
