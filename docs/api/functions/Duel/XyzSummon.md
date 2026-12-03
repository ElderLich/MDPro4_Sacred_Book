# Duel.XyzSummon

## Signature

```lua
Duel.XyzSummon(int player, Card c, [Group|nil materials], [int minc], [int maxc]) -> void
```

## Description

Performs a rule Xyz Summon for player and c using an optional material group and min/max constraints.
Use this in effect operations after checking Card.IsXyzSummonable. The selected Xyz Monster's registered procedure still controls final material legality and overlaying.
The core rejects this during the Damage Step, yields while the summon is processed, and returns no Lua value.

## Parameters

- `player` `int` - Player performing the Xyz Summon.
- `c` `Card` - Xyz Monster to Summon.
- `materials` `Group|nil` optional - Optional material group supplied by the effect.
- `minc` `int` optional - Optional minimum material count override. Defaults to 0.
- `maxc` `int` optional - Optional maximum material count override. Defaults to 0.

## Source

- [`libduel.cpp:4872`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L4872)
- [`Define/def.lua:2017`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L2017)

## Guided Examples

Learn how to use this function in context:

- [Xyz Procedure Guide](/learn/xyz-procedure)

## Used By

[Explore 33 Standard card scripts referencing `Duel.XyzSummon`](/tools/script-explorer?format=standard&mode=code&q=Duel.XyzSummon).

::: details Browse 24 matching cards

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| [Bujinki Ahashima](/examples/cards/71095768) | `71095768` | [Scripts/c71095768.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c71095768.lua) | 1 |
| [Barian's Chaos Draw](/examples/cards/97769122) | `97769122` | [Scripts/c97769122.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c97769122.lua) | 1 |
| Supreme King Dragon Lightwurm | `41908872` | [Scripts/c41908872.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c41908872.lua) | 1 |
| Gagaga Girl - Cell Phone Subtraction | `48393693` | [Scripts/c48393693.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c48393693.lua) | 1 |
| Primrose the Rikka Fairy Duo | `42651293` | [Scripts/c42651293.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c42651293.lua) | 1 |
| Fire King Sanctuary | `65305978` | [Scripts/c65305978.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c65305978.lua) | 1 |
| Lapi, the Wings of Raise Moon | `47828069` | [Scripts/c47828069.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c47828069.lua) | 1 |
| Numbers Last Hope | `4606229` | [Scripts/c4606229.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c4606229.lua) | 1 |
| Salamangreat Zebroid X | `44161893` | [Scripts/c44161893.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c44161893.lua) | 1 |
| Chronomaly Esperanza Glyph | `50797682` | [Scripts/c50797682.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c50797682.lua) | 1 |
| Magicolloidal Sol | `67694706` | [Scripts/c67694706.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c67694706.lua) | 1 |
| Mathmech Superfactorial | `87804365` | [Scripts/c87804365.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c87804365.lua) | 1 |
| Ryzeal Plasma Hole | `33787730` | [Scripts/c33787730.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c33787730.lua) | 1 |
| Gazer Shark | `23536866` | [Scripts/c23536866.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c23536866.lua) | 1 |
| Reincarnation Unveiling Mail | `68663427` | [Scripts/c68663427.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c68663427.lua) | 1 |
| Magikey Locking | `40493210` | [Scripts/c40493210.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c40493210.lua) | 1 |
| Exosister Returnia | `197042` | [Scripts/c197042.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c197042.lua) | 1 |
| Shining Hope Road | `62829077` | [Scripts/c62829077.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c62829077.lua) | 1 |
| The Phantom Knights of Umbrage Veil | `85257384` | [Scripts/c85257384.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c85257384.lua) | 1 |
| Full-Armored Xyz | `39733924` | [Scripts/c39733924.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c39733924.lua) | 1 |
| Here There Be Dragons | `4575541` | [Scripts/c4575541.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c4575541.lua) | 1 |
| Artifacts Unleashed | `56611470` | [Scripts/c56611470.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c56611470.lua) | 1 |
| Hubrow, Founder of the Ominous Observers | `29081251` | [Scripts/c29081251.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c29081251.lua) | 1 |
| K9-ØØ Lupis | `91025875` | [Scripts/c91025875.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c91025875.lua) | 1 |

:::

## Script Examples

### Bujinki Ahashima (`71095768`)

Source: [Scripts/c71095768.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c71095768.lua)

```lua
			Duel.Hint(HINT_SELECTMSG,tp,HINTMSG_SPSUMMON)
			local xyz=xyzg:Select(tp,1,1,nil):GetFirst()
			Duel.XyzSummon(tp,xyz,sg)
		end
	end
```

### Barian's Chaos Draw (`97769122`)

Source: [Scripts/c97769122.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c97769122.lua)

```lua
		local fg=Duel.GetMatchingGroup(c97769122.filter2,tp,LOCATION_MZONE,0,nil)
		local sg=fg:SelectSubGroup(tp,c97769122.gselect,false,1,7,xyz,g)
		Duel.XyzSummon(tp,xyz,sg)
	end
end
```

### Supreme King Dragon Lightwurm (`41908872`)

Source: [Scripts/c41908872.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c41908872.lua)

```lua
				Duel.SynchroSummon(tp,sc,nil)
			else
				Duel.XyzSummon(tp,sc,nil)
			end
		end
```
