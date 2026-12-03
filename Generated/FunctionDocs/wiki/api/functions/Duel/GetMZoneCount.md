# Duel.GetMZoneCount

## Signature

```lua
Duel.GetMZoneCount(int player, [Card|Group|nil targets], [int use_player], [int reason], [int zone]) -> int,int
```

## Description

Counts usable Main Monster Zones as if targets had left. The second return value sets a bit for each blocked position.
use_player, reason, and zone are used by effects that restrict where monsters can be placed.

## How To Use It

EN Shuffle returns one of your monsters to the Deck before summoning its replacement. Its selection filter checks `c:IsAbleToDeck() and Duel.GetMZoneCount(tp,c)>0`. Treating that specific monster as gone allows a legal choice even on a full field.

During resolution the script checks that the monster actually reached the Deck or Extra Deck, then calls `Duel.GetLocationCount(tp,LOCATION_MZONE)>0` on the real field before summoning. [EN Shuffle](https://github.com/Fluorohydride/ygopro-scripts/blob/032545d1b1911be036e1017202eba4fdca112fe7/c10186633.lua#L25-L49)

## Related Functions

- [Duel.GetLocationCount](/api/functions/Duel/GetLocationCount)
- [Duel.GetLocationCountFromEx](/api/functions/Duel/GetLocationCountFromEx)

## Parameters

- `player` `int` - Player whose Monster Zones are checked.
- `targets` `Card|Group|nil` optional - Card or Group treated as leaving the field before the count is checked.
- `use_player` `int` optional - Player treated as placing the monster. Defaults to the current reason player.
- `reason` `int` optional - Placement reason. Defaults to LOCATION_REASON_TOFIELD.
- `zone` `int` optional - Monster Zone mask to restrict the count. Defaults to 0xff.

## Returns

- `int` - Usable Monster Zone count after targets are ignored.
- `int` - Blocked Monster Zone positions after accounting for targets. Bits 5 and 6 are always set for this Main Monster Zone query.

## Source

- [`libduel.cpp:4940`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L4940)
- [`Define/def.lua:2513`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L2513)
