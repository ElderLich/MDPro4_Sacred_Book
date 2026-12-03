# RushDuel.CanSetCard

Alias: `RD.CanSetCard`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.CanSetCard(player, desc, card, effect, break_effect)
```

## Description

Asks whether to Set a legal Spell or Trap, or Special Summon a legal monster face-down and confirm it to the opponent. Returns true when the player accepts and the move is attempted.

### Upstream source comment

```text
可选操作: 把怪兽或魔陷盖放
```


## Source

[`Rush/Utilities/RDAction.lua:533`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDAction.lua#L533)

::: details Read the full Lua implementation

```lua
function RushDuel.CanSetCard(player, desc, card, effect, break_effect)
    local b1 = card:IsType(TYPE_MONSTER) and Duel.GetLocationCount(player, LOCATION_MZONE) > 0 and card:IsCanBeSpecialSummoned(effect, 0, player, false, false, POS_FACEDOWN_DEFENSE)
    local b2 = card:IsType(TYPE_SPELL + TYPE_TRAP) and card:IsSSetable() and (card:IsType(TYPE_FIELD) or Duel.GetLocationCount(player, LOCATION_SZONE) > 0)
    if (b1 or b2) and Duel.SelectEffectYesNo(player, card, desc) then
        if break_effect then
            Duel.BreakEffect()
        end
        if b1 then
            Duel.SpecialSummon(card, 0, player, player, false, false, POS_FACEDOWN_DEFENSE)
            Duel.ConfirmCards(1 - player, card)
            return true
        else
            Duel.SSet(player, card)
            return true
        end
    end
    return false
end
```

:::
