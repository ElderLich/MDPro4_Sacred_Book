# Duel.GetActivityCount

## Signature

```lua
Duel.GetActivityCount(int player, int activity_type1, [int activity_type2], [... int]) -> int,...?
```

## Description

Returns activity counts for player in the same order as the requested activity_type values.
Supported built-in activity types are ACTIVITY_SUMMON, ACTIVITY_NORMALSUMMON, ACTIVITY_SPSUMMON, ACTIVITY_FLIPSUMMON, ACTIVITY_ATTACK, and ACTIVITY_BATTLE_PHASE. Other values, including ACTIVITY_CHAIN in this binding, return 0.

## Parameters

- `player` `int`
- `activity_type1` `int`
- `activity_type2` `int` optional
- `...` `int` optional

## Returns

- `int` - Count for activity_type1.
- `...?` - Additional counts for each extra activity_type.

## Source

- [`libduel.cpp:5070`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L5070)
- [`Define/def.lua:3491`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L3491)

## Guided Examples

Learn how to use this function in context:

- [Activation Legality](/learn/activation-legality)
- [Cost, Target, And Operation Lifecycle](/learn/cost-target-operation-lifecycle)

## Used By

[Explore 84 Standard card scripts referencing `Duel.GetActivityCount`](/tools/script-explorer?format=standard&mode=code&q=Duel.GetActivityCount).

::: details Browse 24 matching cards

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Rank-Up-Magic Astral Force | `45950291` | [Scripts/c45950291.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c45950291.lua) | 1 |
| Lava Golem, Steelcage of the Sun God | `64740385` | [Scripts/c64740385.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c64740385.lua) | 1 |
| Junk Warrior Extreme | `16327715` | [Scripts/c16327715.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c16327715.lua) | 1 |
| Numeron Calling | `77402960` | [Scripts/c77402960.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c77402960.lua) | 2 |
| Numeron Chaos Ritual | `41850466` | [Scripts/c41850466.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c41850466.lua) | 2 |
| Red-Eyes Fusion | `6172122` | [Scripts/c6172122.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c6172122.lua) | 2 |
| Cyber Network | `12670770` | [Scripts/c12670770.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c12670770.lua) | 1 |
| Parallel World Fusion | `54283059` | [Scripts/c54283059.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c54283059.lua) | 1 |
| World of Prophecy | `29146185` | [Scripts/c29146185.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c29146185.lua) | 1 |
| Rank-Up-Magic Admiration of the Thousands | `96142517` | [Scripts/c96142517.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c96142517.lua) | 1 |
| Shining Hope Road | `62829077` | [Scripts/c62829077.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c62829077.lua) | 1 |
| Shadow's Light | `61322713` | [Scripts/c61322713.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c61322713.lua) | 1 |
| Volcanic Queen | `63014935` | [Scripts/c63014935.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c63014935.lua) | 1 |
| Ties of the Brethren | `40450317` | [Scripts/c40450317.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c40450317.lua) | 1 |
| Destiny End Dragoon | `76263644` | [Scripts/c76263644.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c76263644.lua) | 1 |
| Golden Castle of Stromberg | `72283691` | [Scripts/c72283691.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c72283691.lua) | 1 |
| Floowandereeze &amp; Toccan | `17827173` | [Scripts/c17827173.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c17827173.lua) | 1 |
| Skull Flame | `99899504` | [Scripts/c99899504.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c99899504.lua) | 1 |
| Floowandereeze &amp; Stri | `80433039` | [Scripts/c80433039.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c80433039.lua) | 1 |
| Time Maiden | `27107590` | [Scripts/c27107590.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c27107590.lua) | 1 |
| Blackwing - Silverwind the Ascendant | `33236860` | [Scripts/c33236860.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c33236860.lua) | 1 |
| Born from Draconis | `96699830` | [Scripts/c96699830.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c96699830.lua) | 1 |
| Lava Golem | `102380` | [Scripts/c102380.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c102380.lua) | 1 |
| Nekroz of Sophia | `21105106` | [Scripts/c21105106.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c21105106.lua) | 2 |

:::

## Script Examples

### Rank-Up-Magic Astral Force (`45950291`)

Source: [Scripts/c45950291.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c45950291.lua)

```lua
end
function c45950291.thcost(e,tp,eg,ep,ev,re,r,rp,chk)
	if chk==0 then return aux.IsPlayerCanNormalDraw(tp) and Duel.GetActivityCount(tp,ACTIVITY_SPSUMMON)==0 end
	local c=e:GetHandler()
	local e1=Effect.CreateEffect(c)
```

### Lava Golem, Steelcage of the Sun God (`64740385`)

Source: [Scripts/c64740385.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c64740385.lua)

```lua
end
function s.getsummoncount(tp)
	return Duel.GetActivityCount(tp,ACTIVITY_SPSUMMON)
end
function s.splimit(e,c,sump,sumtype,sumpos,targetp,se)
```

### Junk Warrior Extreme (`16327715`)

Source: [Scripts/c16327715.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c16327715.lua)

```lua
end
function s.getsummoncount(tp)
	return Duel.GetActivityCount(tp,ACTIVITY_SPSUMMON)
end
function s.splimit(e,c,sump,sumtype,sumpos,targetp,se)
```
