# RushDuel.ValueDoubleTributeMix

Alias: `RD.ValueDoubleTributeMix`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.ValueDoubleTributeMix(ignore, code, attribute, type, level, race, attack, defense)
```

## Description

Builds a value callback that lets a card count as two Tributes for a summon candidate matching every supplied criterion. Nil skips that criterion. Calling the callback with nil for its effect returns the ignore flag and a table describing the filter for duplicate-grant checks.

### Upstream source comment

```text
效果值: 双重解放
```


## Source

[`Rush/Utilities/RDValue.lua:37`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDValue.lua#L37)

```lua
function RushDuel.ValueDoubleTributeMix(ignore, code, attribute, type, level, race, attack, defense)
    return function(e, c)
        if e == nil then
            return ignore, RushDuel._private_double_tribute_info(code, attribute, type, level, race, attack, defense)
        end
        return (code == nil or c:IsCode(code))
            and (attribute == nil or c:IsAttribute(attribute))
            and (type == nil or c:IsType(type))
            and (level == nil or c:IsLevel(level))
            and (race == nil or c:IsRace(race))
            and (attack == nil or c:IsAttack(attack))
            and (defense == nil or c:IsDefense(defense))
    end
end
```

## Used By

[Explore 1 Rush card script referencing `RushDuel.ValueDoubleTributeMix`](/tools/script-explorer?format=rush&mode=code&q=RushDuel.ValueDoubleTributeMix).

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Multiply Skull | `120261041` | [Rush/Scripts/c120261041.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120261041.lua) | 1 |

## Script Examples

### Multiply Skull (`120261041`)

Source: [Rush/Scripts/c120261041.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120261041.lua)

```lua
end
--Double Tribute
cm.trival=RD.ValueDoubleTributeMix(true,nil,ATTRIBUTE_DARK,TYPE_EFFECT,nil,RACE_FIEND,0,0)
```
