# Duel.GetLP

## Signature

```lua
Duel.GetLP(int player) -> int
```

## Description

Returns player's current LP.

## Parameters

- `player` `int`

## Returns

- `int`

## Source

- [`libduel.cpp:4850`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L4850)
- [`Define/def.lua:1847`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L1847)

## Used By

[Explore 273 Standard card scripts referencing `Duel.GetLP`](/tools/script-explorer?format=standard&mode=code&q=Duel.GetLP).

::: details Browse 24 matching cards

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| [Odd-Eyes Revolution Dragon](/examples/cards/16306932) | `16306932` | [Scripts/c16306932.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c16306932.lua) | 2 |
| Aroma Blend | `25861589` | [Scripts/c25861589.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c25861589.lua) | 4 |
| Mixeroid | `71340250` | [Scripts/c71340250.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c71340250.lua) | 1 |
| Soul of the Supreme King | `92428405` | [Scripts/c92428405.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c92428405.lua) | 1 |
| Chaos Emperor, the Dragon of Armageddon | `4538826` | [Scripts/c4538826.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c4538826.lua) | 1 |
| Gishki Nekromirror | `36982581` | [Scripts/c36982581.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c36982581.lua) | 1 |
| Trickstar Light Stage | `35371948` | [Scripts/c35371948.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c35371948.lua) | 2 |
| GMX - VELOX | `82706696` | [Scripts/c82706696.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c82706696.lua) | 1 |
| Dinomorphia Frenzy | `78420796` | [Scripts/c78420796.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c78420796.lua) | 2 |
| Nirvana High Paladin | `80896940` | [Scripts/c80896940.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c80896940.lua) | 1 |
| Spirit Poacher | `85150300` | [Scripts/c85150300.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c85150300.lua) | 2 |
| Dinomorphia Domain | `26631975` | [Scripts/c26631975.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c26631975.lua) | 2 |
| Mamonaka the Vaylantz United | `40680521` | [Scripts/c40680521.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c40680521.lua) | 1 |
| Gunkan Sushipyard Seaside Supper Spot | `62200831` | [Scripts/c62200831.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c62200831.lua) | 1 |
| Rank-Up-Magic Zexal Force | `36224040` | [Scripts/c36224040.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c36224040.lua) | 2 |
| Black-Winged Assault Dragon | `73218989` | [Scripts/c73218989.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c73218989.lua) | 1 |
| The Winged Dragon of Ra, Sun God of Darkness | `10000100` | [Scripts/c10000100.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c10000100.lua) | 1 |
| Dangers of the Divine | `22082432` | [Scripts/c22082432.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c22082432.lua) | 1 |
| Machina Ruinforce | `46033517` | [Scripts/c46033517.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c46033517.lua) | 2 |
| Bramble Rose Dragon | `6560411` | [Scripts/c6560411.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c6560411.lua) | 1 |
| Tragic Twin Twined Jewels | `81143465` | [Scripts/c81143465.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c81143465.lua) | 1 |
| Vesper Girsu | `97345699` | [Scripts/c97345699.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c97345699.lua) | 1 |
| Cynet Circuit | `82886276` | [Scripts/c82886276.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c82886276.lua) | 1 |
| Heavy Polymerization | `58570206` | [Scripts/c58570206.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c58570206.lua) | 1 |

:::

## Script Examples

### Odd-Eyes Revolution Dragon (`16306932`)

Source: [Scripts/c16306932.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c16306932.lua)

```lua
end
function c16306932.atkval(e,c)
	return math.floor(Duel.GetLP(1-e:GetHandlerPlayer())/2)
end
function c16306932.tdcost(e,tp,eg,ep,ev,re,r,rp,chk)
```

### Aroma Blend (`25861589`)

Source: [Scripts/c25861589.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c25861589.lua)

```lua
		local chkf=tp
		local mg1=Duel.GetFusionMaterial(tp):Filter(Card.IsAbleToRemove,nil)
		if Duel.GetLP(tp)>Duel.GetLP(1-tp) then
			local sg=Duel.GetMatchingGroup(s.exfilter0,tp,LOCATION_GRAVE,0,nil)
			if sg:GetCount()>0 then
```

### Mixeroid (`71340250`)

Source: [Scripts/c71340250.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c71340250.lua)

```lua
			and Duel.IsExistingMatchingCard(c71340250.spfilter,tp,LOCATION_EXTRA,0,1,nil,e,tp,cg:GetCount())
	end
	Duel.PayLPCost(tp,math.floor(Duel.GetLP(tp)/2))
	local cg=Duel.GetMatchingGroup(c71340250.cfilter,tp,LOCATION_GRAVE,0,nil)
	local tg=Duel.GetMatchingGroup(c71340250.spfilter,tp,LOCATION_EXTRA,0,nil,e,tp,cg:GetCount())
```
