# RushDuel.RitualToDeck

Alias: `RD.RitualToDeck`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.RitualToDeck(tp, mat)
```

## Description

Reveals face-down Ritual Materials to the opponent, then returns the selected group using the Deck shuffle sequence with the effect, material and Ritual reasons.

### Upstream source comment

```text
素材去向: 卡组
```


## Source

[`Rush/Utilities/RDRitual.lua:481`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDRitual.lua#L481)

```lua
function RushDuel.RitualToDeck(tp, mat)
    local g = mat:Filter(Card.IsFacedown, nil)
    if #g > 0 then
        Duel.ConfirmCards(1 - tp, g)
    end
    Duel.SendtoDeck(mat, nil, SEQ_DECKSHUFFLE, REASON_EFFECT + REASON_MATERIAL + REASON_RITUAL)
end
```
