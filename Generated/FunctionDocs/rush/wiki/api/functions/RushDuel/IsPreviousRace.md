# RushDuel.IsPreviousRace

Alias: `RD.IsPreviousRace`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.IsPreviousRace(card, race)
```

## Description

Tests for any overlap between the card's previous on-field race and the requested race mask.

### Upstream source comment

```text
条件: 位置变化前的种族
```


## Source

[`Rush/Utilities/RDCondition.lua:210`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCondition.lua#L210)

```lua
function RushDuel.IsPreviousRace(card, race)
    return (card:GetPreviousRaceOnField() & race) ~= 0
end
```
