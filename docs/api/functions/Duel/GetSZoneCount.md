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

## Guided Examples

Learn how to use this function in context:

- [Field Zones And Sequences](/learn/field-zones-and-sequences)

## Used By

[Explore 19 Standard card scripts referencing `Duel.GetSZoneCount`](/tools/script-explorer?format=standard&mode=code&q=Duel.GetSZoneCount).

::: details Browse 19 matching cards

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Hrimnir the Divine Follower | `49904658` | [Scripts/c49904658.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c49904658.lua) | 1 |
| Paleozoic Cambroraster | `36346532` | [Scripts/c36346532.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c36346532.lua) | 1 |
| Parametalfoes Melcaster | `10024317` | [Scripts/c10024317.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c10024317.lua) | 1 |
| Mart, Knight of the Winter Raven | `79980427` | [Scripts/c79980427.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c79980427.lua) | 1 |
| Zenet-Mose Nekhbet | `10884847` | [Scripts/c10884847.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c10884847.lua) | 1 |
| That's 10! | `97223101` | [Scripts/c97223101.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c97223101.lua) | 1 |
| Amazement Precious Park | `33773528` | [Scripts/c33773528.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c33773528.lua) | 1 |
| The Weather Painter Sun | `54895237` | [Scripts/c54895237.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c54895237.lua) | 1 |
| Sunvine Shrine | `27946124` | [Scripts/c27946124.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c27946124.lua) | 1 |
| Raremetalfoes Bismugear | `18716735` | [Scripts/c18716735.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c18716735.lua) | 1 |
| The Weather Painter Thunder | `91299846` | [Scripts/c91299846.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c91299846.lua) | 1 |
| Crystal Tree | `47408488` | [Scripts/c47408488.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c47408488.lua) | 1 |
| Artifact Ignition | `29223325` | [Scripts/c29223325.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c29223325.lua) | 1 |
| Trap Holic | `22377092` | [Scripts/c22377092.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c22377092.lua) | 1 |
| Metalfoes Silverd | `7868571` | [Scripts/c7868571.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c7868571.lua) | 1 |
| Metalfoes Volflame | `69351984` | [Scripts/c69351984.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c69351984.lua) | 1 |
| Metalfoes Steelen | `60473572` | [Scripts/c60473572.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c60473572.lua) | 1 |
| Metalfoes Goldriver | `33256280` | [Scripts/c33256280.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c33256280.lua) | 1 |
| Terrors of the Overroot | `63086455` | [Scripts/c63086455.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c63086455.lua) | 1 |

:::

## Script Examples

### Hrimnir the Divine Follower (`49904658`)

Source: [Scripts/c49904658.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c49904658.lua)

```lua
end
function s.rcheck(g,tp)
	return Duel.GetSZoneCount(tp,g)>0 and Duel.CheckReleaseGroupEx(tp,Auxiliary.IsInGroup,#g,REASON_COST,true,nil,g)
end
function s.cost(e,tp,eg,ep,ev,re,r,rp,chk)
```

### Paleozoic Cambroraster (`36346532`)

Source: [Scripts/c36346532.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c36346532.lua)

```lua
end
function c36346532.cfilter(c,tp)
	return c:GetSequence()<5 and c:IsFacedown() and c:IsAbleToGrave() and Duel.GetSZoneCount(tp,c)>0
		and Duel.IsExistingMatchingCard(c36346532.setfilter,tp,LOCATION_DECK,0,1,nil,c,tp)
end
```

### Parametalfoes Melcaster (`10024317`)

Source: [Scripts/c10024317.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c10024317.lua)

```lua
function c10024317.desfilter(c,tp)
	if c:IsFacedown() then return false end
	return Duel.GetSZoneCount(tp,c)>0 and Duel.IsExistingMatchingCard(c10024317.filter,tp,LOCATION_DECK,0,1,nil,true)
end
function c10024317.filter(c,ignore)
```
