# Duel.AdjustAll

## Signature

```lua
Duel.AdjustAll() -> void
```

## Description

Immediately refreshes field information.

## Source

- [`libduel.cpp:4968`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L4968)
- [`Define/def.lua:2691`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L2691)

## Used By

[Explore 66 Standard card scripts referencing `Duel.AdjustAll`](/tools/script-explorer?format=standard&mode=code&q=Duel.AdjustAll).

::: details Browse 24 matching cards

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| [Surprise Fusion](/examples/cards/35167375) | `35167375` | [Scripts/c35167375.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c35167375.lua) | 1 |
| [Accel Synchro Stardust Dragon](/examples/cards/30983281) | `30983281` | [Scripts/c30983281.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c30983281.lua) | 1 |
| [Aiwass, Divine Spirit of the Law](/examples/cards/84288367) | `84288367` | [Scripts/c84288367.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c84288367.lua) | 1 |
| [Necromancer of Dragon Magic](/examples/cards/22011594) | `22011594` | [Scripts/c22011594.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c22011594.lua) | 1 |
| [Bujinki Ahashima](/examples/cards/71095768) | `71095768` | [Scripts/c71095768.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c71095768.lua) | 1 |
| [Barian's Chaos Draw](/examples/cards/97769122) | `97769122` | [Scripts/c97769122.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c97769122.lua) | 1 |
| K9-EW Special Release Experiment | `26585784` | [Scripts/c26585784.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c26585784.lua) | 1 |
| The Phantom Knights' Rank-Up-Magic Requiem | `62104532` | [Scripts/c62104532.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c62104532.lua) | 1 |
| Melffy Rabbys | `46955132` | [Scripts/c46955132.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c46955132.lua) | 1 |
| Final Journey of the Soul | `85121747` | [Scripts/c85121747.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c85121747.lua) | 1 |
| Kewl Tune Remix | `88170262` | [Scripts/c88170262.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c88170262.lua) | 1 |
| R-Genex Turing | `61052897` | [Scripts/c61052897.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c61052897.lua) | 1 |
| Link into the VRAINS! | `28827503` | [Scripts/c28827503.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c28827503.lua) | 1 |
| Gagaga Girl - Cell Phone Subtraction | `48393693` | [Scripts/c48393693.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c48393693.lua) | 1 |
| Sleepy Scapegoats | `3129527` | [Scripts/c3129527.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c3129527.lua) | 1 |
| Worldsea Dragon Zealantis | `45112597` | [Scripts/c45112597.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c45112597.lua) | 1 |
| Performapal Odd-Eyes Synchron | `82224646` | [Scripts/c82224646.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c82224646.lua) | 1 |
| Keel, Shipwright Fur Hire | `66736884` | [Scripts/c66736884.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c66736884.lua) | 1 |
| Whisker Blitzclique | `85523502` | [Scripts/c85523502.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c85523502.lua) | 1 |
| Ghostrick Art | `27872075` | [Scripts/c27872075.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c27872075.lua) | 1 |
| Vesper Girsu | `97345699` | [Scripts/c97345699.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c97345699.lua) | 1 |
| Gunkan Suship Shari Red | `63748694` | [Scripts/c63748694.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c63748694.lua) | 1 |
| Daigusto Laplampilica | `76937326` | [Scripts/c76937326.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c76937326.lua) | 1 |
| Numbers Last Hope | `4606229` | [Scripts/c4606229.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c4606229.lua) | 1 |

:::

## Script Examples

### Surprise Fusion (`35167375`)

Source: [Scripts/c35167375.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c35167375.lua)

```lua
		e2:SetReset(RESET_EVENT+RESETS_STANDARD)
		ec:RegisterEffect(e2)
		Duel.AdjustAll()
		if ec:IsControler(1-tp) or not cres then return false end
		local chkf=tp
```

### Accel Synchro Stardust Dragon (`30983281`)

Source: [Scripts/c30983281.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c30983281.lua)

```lua
	end
	Duel.SpecialSummonComplete()
	Duel.AdjustAll()
	local tg=Duel.GetMatchingGroup(Card.IsSynchroSummonable,tp,LOCATION_EXTRA,0,nil,nil)
	if res and tg:GetCount()>0 then
```

### Aiwass, Divine Spirit of the Law (`84288367`)

Source: [Scripts/c84288367.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c84288367.lua)

```lua
	if c:IsRelateToChain() and aux.NecroValleyFilter()(c)
		and Duel.SpecialSummon(c,0,tp,tp,false,false,POS_FACEUP)>0 then
		Duel.AdjustAll()
		local chkf=tp
		local mg1=Duel.GetFusionMaterial(tp):Filter(s.filter1,nil,e)
```
