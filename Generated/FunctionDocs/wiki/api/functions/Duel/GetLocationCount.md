# Duel.GetLocationCount

## Signature

```lua
Duel.GetLocationCount(int player, int location, [int use_player], [int reason], [int zone]) -> int,int
```

## Description

Counts the usable Main Monster Zones or ordinary Spell & Trap Zones on player's field. In the second return value, a set bit marks a blocked position.
location is normally LOCATION_MZONE or LOCATION_SZONE. use_player, reason, and zone are used by effects that restrict where cards can be placed, such as Kaiser Colosseum-style restrictions.
The count can be negative, so scripts that free a zone as a cost sometimes check ft &gt; -1 instead of ft &gt; 0.

## How To Use It

Codebreaker Virus Berserker can summon to linked zones on either field. For each destination player `p`, its operation restricts the query to linked zones and converts the blocked-position mask to candidate destinations:

```lua
zone[p]=Duel.GetLinkedZone(p)&0xff
local _,flag_tmp=Duel.GetLocationCount(p,LOCATION_MZONE,tp,LOCATION_REASON_TOFIELD,zone[p])
flag[p]=(~flag_tmp)&0x7f
```

The first argument selects the field. The third argument identifies the player placing the monster. The card checks the count and the monster's summon eligibility before offering the choice. A zone-count limit can reduce the count even with an empty slot. [Codebreaker Virus Berserker](https://github.com/Fluorohydride/ygopro-scripts/blob/032545d1b1911be036e1017202eba4fdca112fe7/c48736598.lua#L49-L80)

## Related Functions

- [Duel.GetMZoneCount](/api/functions/Duel/GetMZoneCount)
- [Duel.GetSZoneCount](/api/functions/Duel/GetSZoneCount)
- [Duel.GetLocationCountFromEx](/api/functions/Duel/GetLocationCountFromEx)

## Parameters

- `player` `int` - Player whose field is checked.
- `location` `int` - Location to count, normally LOCATION_MZONE or LOCATION_SZONE.
- `use_player` `int` optional - Player treated as placing the card. Defaults to the current reason player.
- `reason` `int` optional - Placement reason such as LOCATION_REASON_TOFIELD or LOCATION_REASON_CONTROL. Defaults to LOCATION_REASON_TOFIELD.
- `zone` `int` optional - Zone mask to restrict the count. Defaults to 0xff.

## Returns

- `int` - Available zone count. The core comment notes this can be negative.
- `int` - Blocked positions. For the five ordinary slots, (~blocked) & 0x1f selects the open positions.

## Source

- [`libduel.cpp:4939`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L4939)
- [`Define/def.lua:2502`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L2502)
