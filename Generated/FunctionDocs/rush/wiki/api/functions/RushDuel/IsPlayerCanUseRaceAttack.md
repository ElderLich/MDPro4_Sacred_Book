# RushDuel.IsPlayerCanUseRaceAttack

Alias: `RD.IsPlayerCanUseRaceAttack`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.IsPlayerCanUseRaceAttack(player, race)
```

## Description

Rejects a player with the Rush general attack-ban marker. A race-specific restriction also rejects the requested race when its value mask covers every bit in the requested mask.

### Upstream source comment

```text
条件: 玩家是否能够使用特定种族进行攻击
```


## Source

[`Rush/Utilities/RDCondition.lua:404`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCondition.lua#L404)

```lua
function RushDuel.IsPlayerCanUseRaceAttack(player, race)
    if Duel.IsPlayerAffectedByEffect(player, EFFECT_PLAYER_CANNOT_ATTACK) then
        return false
    end
    local effects = {Duel.IsPlayerAffectedByEffect(player, EFFECT_PLAYER_RACE_CANNOT_ATTACK)}
    for i, effect in ipairs(effects) do
        if (race & effect:GetValue()) == race then
            return false
        end
    end
    return true
end
```
