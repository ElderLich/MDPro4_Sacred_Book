# RushDuel.IsCanChangeRace

Alias: `RD.IsCanChangeRace`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.IsCanChangeRace(card, race)
```

## Description

If no applicable race change is active, compares the card's race with the proposed race. A last applicable untagged change allows another change. For a Rush-labeled change, it instead checks whether the card currently has that existing effect's race and rejects the change if it does.

### Upstream source comment

```text
条件: 可以被改变种族
```


## Source

[`Rush/Utilities/RDCondition.lua:359`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCondition.lua#L359)

::: details Read the full Lua implementation

```lua
function RushDuel.IsCanChangeRace(card, race)
    local effects = {card:IsHasEffect(EFFECT_CHANGE_RACE)}
    local curret = card:GetOriginalRace()
    local active = nil
    for i, effect in ipairs(effects) do
        local value = effect:GetValue()
        if value ~= curret or effect:GetLabel() == FLAG_ATTACH_EFFECT then
            curret = value
            active = effect
        end
    end
    -- 被改变了种族
    if active then
        if active:GetLabel() ~= FLAG_ATTACH_EFFECT then
            -- 不是赋予类效果，可以随便更改
            return true
        else
            return not card:IsRace(curret)
        end
    else
        return not card:IsRace(race)
    end
end
```

:::
