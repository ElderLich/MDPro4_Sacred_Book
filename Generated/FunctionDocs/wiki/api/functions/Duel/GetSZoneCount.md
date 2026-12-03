# Duel.GetSZoneCount

## Signature

```lua
Duel.GetSZoneCount(int player, [Card|Group|nil targets], [int use_player], [int reason], [int zone]) -> int,int
```

## Description

Counts the five ordinary Spell & Trap Zones available to player as if targets had left. The second return value sets a bit for each blocked position.
The additional use_player and reason parameters are used by effects that restrict zones, such as Kaiser Colosseum.

## How To Use It

Parametalfoes Melcaster destroys a face-up card before setting a card from the Deck. Its selection filter tests `Duel.GetSZoneCount(tp,c)>0`. With all five ordinary Spell & Trap Zones occupied, destroying a card in one of those slots can free space. Destroying a monster in a Monster Zone leaves all five occupied. [Parametalfoes Melcaster](https://github.com/Fluorohydride/ygopro-scripts/blob/032545d1b1911be036e1017202eba4fdca112fe7/c10024317.lua#L29-L36)

## Related Functions

- [Duel.GetLocationCount](/api/functions/Duel/GetLocationCount)
- [Duel.CheckLocation](/api/functions/Duel/CheckLocation)

## Parameters

- `player` `int` - Player whose Spell & Trap Zones are checked.
- `targets` `Card|Group|nil` optional - Card or Group treated as leaving the field before the count is checked.
- `use_player` `int` optional - Player treated as placing the card. Defaults to the current reason player.
- `reason` `int` optional - Placement reason. Defaults to LOCATION_REASON_TOFIELD.
- `zone` `int` optional - Spell & Trap Zone mask to restrict the count. Defaults to 0xff.

## Returns

- `int` - Usable Spell & Trap Zone count after targets are ignored.
- `int` - Blocked Spell & Trap Zone positions, using bits 0 through 4.

## Source

- [`libduel.cpp:4941`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L4941)
- [`Define/def.lua:2524`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L2524)
