# Card.GetBaseAttack

## Signature

```lua
Card.GetBaseAttack(Card c) -> int
```

## Description

Returns c's current base ATK, with unknown or negative ATK reported as 0.

## Parameters

- `c` `Card`

## Returns

- `int`

## Source

- [`libcard.cpp:3495`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3495)
- [`Define/def.lua:408`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L408)

## Guided Examples

Learn how to use this function in context:

- [Min/Max Stat Card Selection](/learn/min-max-stat-selection)

## Used By

[Explore 332 Standard card scripts referencing `Card.GetBaseAttack`](/tools/script-explorer?format=standard&mode=code&q=Card.GetBaseAttack).

::: details Browse 24 matching cards

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Gishki Nekromirror | `36982581` | [Scripts/c36982581.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c36982581.lua) | 1 |
| Performapal Celestial Magician | `58092907` | [Scripts/c58092907.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c58092907.lua) | 1 |
| Number 38: Hope Harbinger Dragon Titanic Galaxy | `63767246` | [Scripts/c63767246.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c63767246.lua) | 2 |
| Timebreaker Magician | `80335817` | [Scripts/c80335817.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c80335817.lua) | 1 |
| Spirit Poacher | `85150300` | [Scripts/c85150300.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c85150300.lua) | 2 |
| Madolche Dessert | `51650038` | [Scripts/c51650038.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c51650038.lua) | 1 |
| Kaiki the Unity Star | `60822251` | [Scripts/c60822251.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c60822251.lua) | 1 |
| Meklord Astro the Eradicator | `2992036` | [Scripts/c2992036.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c2992036.lua) | 1 |
| Earthbound Servant Geo Gremlina | `33202303` | [Scripts/c33202303.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c33202303.lua) | 4 |
| World Legacy Collapse | `36197902` | [Scripts/c36197902.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c36197902.lua) | 2 |
| Argostars - Giantslaying | `30964246` | [Scripts/c30964246.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c30964246.lua) | 1 |
| Megaroid City | `44139064` | [Scripts/c44139064.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c44139064.lua) | 1 |
| Eternal Bond | `45283341` | [Scripts/c45283341.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c45283341.lua) | 1 |
| Bunnillin Soft | `4104784` | [Scripts/c4104784.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c4104784.lua) | 1 |
| Keel, Shipwright Fur Hire | `66736884` | [Scripts/c66736884.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c66736884.lua) | 1 |
| Destiny HERO - Dreadnought Master | `54641720` | [Scripts/c54641720.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c54641720.lua) | 1 |
| Sudden Thunder Swamp | `23611122` | [Scripts/c23611122.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c23611122.lua) | 1 |
| Shichi-Go-San | `11035075` | [Scripts/c11035075.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c11035075.lua) | 1 |
| Marincess Truth Heart | `66338401` | [Scripts/c66338401.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c66338401.lua) | 1 |
| Soul of the Supreme Celestial King | `76840111` | [Scripts/c76840111.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c76840111.lua) | 1 |
| Salamangreat Sanctuary | `1295111` | [Scripts/c1295111.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c1295111.lua) | 2 |
| Magikey Deity - Ashtartu | `26988374` | [Scripts/c26988374.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c26988374.lua) | 3 |
| Allure Dance | `68316358` | [Scripts/c68316358.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c68316358.lua) | 1 |
| Clockwork Knight | `41739381` | [Scripts/c41739381.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c41739381.lua) | 1 |

:::

## Script Examples

### Gishki Nekromirror (`36982581`)

Source: [Scripts/c36982581.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c36982581.lua)

```lua
		Duel.BreakEffect()
		if Duel.SpecialSummon(tc,SUMMON_TYPE_RITUAL,tp,tp,false,true,POS_FACEUP)>0 then
			Duel.SetLP(tp,Duel.GetLP(tp)-tc:GetBaseAttack())
			tc:CompleteProcedure()
		end
```

### Performapal Celestial Magician (`58092907`)

Source: [Scripts/c58092907.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c58092907.lua)

```lua
		e3:SetType(EFFECT_TYPE_SINGLE)
		e3:SetCode(EFFECT_SET_ATTACK_FINAL)
		e3:SetValue(c:GetBaseAttack()*2)
		e3:SetReset(RESET_EVENT+RESETS_STANDARD+RESET_DISABLE+RESET_PHASE+PHASE_END)
		c:RegisterEffect(e3)
```

### Number 38: Hope Harbinger Dragon Titanic Galaxy (`63767246`)

Source: [Scripts/c63767246.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c63767246.lua)

```lua
end
function c63767246.atkfilter1(c,tp)
	return c:IsReason(REASON_BATTLE+REASON_EFFECT) and c:IsType(TYPE_XYZ) and c:GetBaseAttack()>0
		and c:IsPreviousLocation(LOCATION_MZONE) and c:IsPreviousControler(tp)
end
```
