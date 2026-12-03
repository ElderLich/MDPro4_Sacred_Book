# RushDuel.ValueEffectIndesType

Alias: `RD.ValueEffectIndesType`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.ValueEffectIndesType([int self_type], [int opponent_type], [bool ignore]) -> function
```

## Description

Builds the value callback for protection from destruction by card effects. When an effect would destroy the monster, the callback selects the type mask for the responsible player and tests the destroying effect's active type. Rush helpers also call it with nil to inspect the two masks before attaching more protection.

## Parameters

- `self_type` `int` (optional) — Types of effects from the protective effect's owner to block. Defaults to 0.
- `opponent_type` `int` (optional) — Types of effects from the other player to block. Defaults to 0.
- `ignore` `bool` (optional) — When true, an existing protection using this value is omitted from the helper's duplicate-coverage check.

## Returns

- `function`: Value callback (effect, destroying_effect, reason_player). Called with nil it returns ignore, self mask and opponent mask.

## Example

```lua
-- Defender of Dragon Sorcerers (c120120031.lua) gives protection from the opponent's effects.
cm.indval=RD.ValueEffectIndesType(0,TYPE_MONSTER+TYPE_SPELL+TYPE_TRAP)
```

## Source

[`Rush/Utilities/RDValue.lua:108`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDValue.lua#L108)

```lua
function RushDuel.ValueEffectIndesType(self_type, opponent_type, ignore)
    local s_type = self_type or 0
    local o_type = opponent_type or 0
    return function(e, re, rp)
        if e == nil then
            return ignore or false, s_type, o_type
        end
        local op = e:GetOwnerPlayer()
        if rp == op then
            return s_type ~= 0 and re:IsActiveType(s_type)
        else
            return o_type ~= 0 and re:IsActiveType(o_type)
        end
    end
end
```

## Used By

[Explore 176 Rush card scripts referencing `RushDuel.ValueEffectIndesType`](/tools/script-explorer?format=rush&mode=code&q=RushDuel.ValueEffectIndesType).

::: details Browse 24 matching cards

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| [Lufer the Symbol of the Devils](/examples/rush-cards/120309059) | `120309059` | [Rush/Scripts/c120309059.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120309059.lua) | 1 |
| [Rising Protect](/examples/rush-cards/120304055) | `120304055` | [Rush/Scripts/c120304055.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120304055.lua) | 1 |
| [Sunset Rebirth](/examples/rush-cards/120257066) | `120257066` | [Rush/Scripts/c120257066.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120257066.lua) | 1 |
| [Supreme Machine Magnum Overlord](/examples/rush-cards/120150002) | `120150002` | [Rush/Scripts/c120150002.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120150002.lua) | 1 |
| Sevens Road Protection | `120217021` | [Rush/Scripts/c120217021.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120217021.lua) | 1 |
| Voidvelg Kyrie | `120244006` | [Rush/Scripts/c120244006.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120244006.lua) | 1 |
| Fusionic Defense | `120257064` | [Rush/Scripts/c120257064.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120257064.lua) | 1 |
| Celeb Rose Influencers | `120257044` | [Rush/Scripts/c120257044.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120257044.lua) | 1 |
| Sevens Road Charmy Witch | `120260062` | [Rush/Scripts/c120260062.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120260062.lua) | 1 |
| Tamabot King Golem | `120285039` | [Rush/Scripts/c120285039.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120285039.lua) | 1 |
| Voidvelg Elysium | `120227001` | [Rush/Scripts/c120227001.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120227001.lua) | 1 |
| Voidvelg Elysium | `120273004` | [Rush/Scripts/c120273004.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120273004.lua) | 1 |
| Super Princess of the Flock - Max Mutton \[L\] | `120293007` | [Rush/Scripts/c120293007.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120293007.lua) | 1 |
| Divinebreath the Orchestral Music Fiend | `120247018` | [Rush/Scripts/c120247018.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120247018.lua) | 1 |
| Cosmostar the Hypernova Polairy | `120311013` | [Rush/Scripts/c120311013.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120311013.lua) | 1 |
| Roaring Firestorm Volcalize Phoenix | `120249016` | [Rush/Scripts/c120249016.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120249016.lua) | 1 |
| OuTerverSe Burst Oblivion | `120290008` | [Rush/Scripts/c120290008.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120290008.lua) | 1 |
| Eternal Galactica Oblivion | `120244035` | [Rush/Scripts/c120244035.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120244035.lua) | 1 |
| Abysskite Ultimail | `120239048` | [Rush/Scripts/c120239048.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120239048.lua) | 1 |
| Dragonic Escape | `120249062` | [Rush/Scripts/c120249062.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120249062.lua) | 1 |
| Ultra Evolution Miracle | `120274051` | [Rush/Scripts/c120274051.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120274051.lua) | 1 |
| Conduction Alchemicalizer Suirai | `120254042` | [Rush/Scripts/c120254042.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120254042.lua) | 1 |
| Fate of the World | `120271054` | [Rush/Scripts/c120271054.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120271054.lua) | 1 |
| Transam Variable Linac | `120245002` | [Rush/Scripts/c120245002.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120245002.lua) | 1 |

:::

## Script Examples

### Lufer the Symbol of the Devils (`120309059`)

Source: [Rush/Scripts/c120309059.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120309059.lua)

```lua
end
--Activate
cm.indval=RD.ValueEffectIndesType(TYPE_MONSTER+TYPE_SPELL+TYPE_TRAP,TYPE_MONSTER+TYPE_SPELL+TYPE_TRAP)
function cm.confilter(c,tp)
	return c:GetSummonPlayer()==tp
```

### Rising Protect (`120304055`)

Source: [Rush/Scripts/c120304055.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120304055.lua)

```lua
end
--Activate
cm.indval=RD.ValueEffectIndesType(TYPE_MONSTER+TYPE_SPELL+TYPE_TRAP,TYPE_MONSTER+TYPE_SPELL+TYPE_TRAP)
function cm.filter(c)
	return (cm.filter1(c) or cm.filter2(c)) and c:IsAbleToHand()
```

### Sunset Rebirth (`120257066`)

Source: [Rush/Scripts/c120257066.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120257066.lua)

```lua
end
--Activate
cm.indval=RD.ValueEffectIndesType(0,TYPE_MONSTER+TYPE_SPELL+TYPE_TRAP)
function cm.confilter(c,tp)
	return RD.IsPreviousControler(c,tp) and c:IsPreviousLocation(LOCATION_MZONE)
```
