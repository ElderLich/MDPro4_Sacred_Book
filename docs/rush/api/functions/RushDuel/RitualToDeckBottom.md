# RushDuel.RitualToDeckBottom

Alias: `RD.RitualToDeckBottom`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.RitualToDeckBottom(tp, mat)
```

## Description

Reveals face-down Ritual Materials, then passes the selected group to the Deck-bottom placement helper with the effect, material and Ritual reasons.

### Upstream source comment

```text
素材去向: 卡组下面
```


## Source

[`Rush/Utilities/RDRitual.lua:489`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDRitual.lua#L489)

```lua
function RushDuel.RitualToDeckBottom(tp, mat)
    local g = mat:Filter(Card.IsFacedown, nil)
    if #g > 0 then
        Duel.ConfirmCards(1 - tp, g)
    end
    Auxiliary.PlaceCardsOnDeckBottom(tp, mat, REASON_EFFECT + REASON_MATERIAL + REASON_RITUAL)
end
```

## Used By

The Rush card-script index contains no direct reference to `RushDuel.RitualToDeckBottom`.
