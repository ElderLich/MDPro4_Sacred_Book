# Duel.GetLocationCountFromEx

## Signature

```lua
Duel.GetLocationCountFromEx(int player, [int reason_player], [Group|Card|nil targets], [Card|int|nil sc], [int zone]) -> int,int
```

## Description

Returns the usable Monster Zone count for a Special Summon from the Extra Deck, followed by a mask whose set bits mark blocked destinations.
reason_player defaults to the current reason player. targets are treated as leaving the field before the count is checked.

## How To Use It

Beta Evolution Pill - Ultranscendance can summon from the Deck or Extra Deck. While choosing the two Tributes, its candidate filter uses the zone query that matches the candidate's origin:

```lua
if c:IsLocation(LOCATION_DECK) then
    check=Duel.GetMZoneCount(tp,g)>0
elseif c:IsLocation(LOCATION_EXTRA) then
    check=Duel.GetLocationCountFromEx(tp,tp,g,c)>0
end
```

`g` contains the proposed Tributes. In the Extra Deck branch, `c` is the candidate monster, so its applicable Extra Deck placement rules enter the calculation. The cost selection still has to satisfy the card's material and summon filters. [Beta Evolution Pill - Ultranscendance](https://github.com/Fluorohydride/ygopro-scripts/blob/032545d1b1911be036e1017202eba4fdca112fe7/c23969415.lua#L18-L35)

## Related Functions

- [Duel.GetMZoneCount](/api/functions/Duel/GetMZoneCount)
- [Card.IsCanBeSpecialSummoned](/api/functions/Card/IsCanBeSpecialSummoned)

## Parameters

- `player` `int`
- `reason_player` `int` optional
- `targets` `Group|Card|nil` optional
- `sc` `Card|int|nil` optional - Extra Deck monster being summoned, or its type mask. A numeric type containing TYPE_PENDULUM represents a face-up Pendulum Monster.
- `zone` `int` optional

## Returns

- `int` - Number of usable Monster Zones.
- `int` - Blocked Monster Zone positions. Bits 0 through 6 correspond to the destination player's sequences.

## Source

- [`libduel.cpp:4942`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L4942)
- [`Define/def.lua:2534`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L2534)
