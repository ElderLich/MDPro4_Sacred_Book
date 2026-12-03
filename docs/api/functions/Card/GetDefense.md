# Card.GetDefense

## Signature

```lua
Card.GetDefense(Card c) -> int
```

## Description

Returns c's current DEF. Unknown or negative DEF values are clamped to 0 by this binding.

## Parameters

- `c` `Card`

## Returns

- `int`

## Source

- [`libcard.cpp:3497`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3497)
- [`Define/def.lua:418`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L418)

## Guided Examples

Learn how to use this function in context:

- [Min/Max Stat Card Selection](/learn/min-max-stat-selection)

## Used By

[Explore 122 Standard card scripts referencing `Card.GetDefense`](/tools/script-explorer?format=standard&mode=code&q=Card.GetDefense).

::: details Browse 24 matching cards

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Duel Link Dragon, the Duel Dragon | `60025883` | [Scripts/c60025883.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c60025883.lua) | 1 |
| Gladiator Beast Gaiodiaz | `90957527` | [Scripts/c90957527.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c90957527.lua) | 2 |
| Nemleria Louve | `57296396` | [Scripts/c57296396.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c57296396.lua) | 1 |
| Amaze Attraction Wonder Wheel | `93473606` | [Scripts/c93473606.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c93473606.lua) | 1 |
| Gilti-Gearfried the Magical Steel Knight | `49161188` | [Scripts/c49161188.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c49161188.lua) | 2 |
| Melffy Staring Contest | `76981308` | [Scripts/c76981308.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c76981308.lua) | 1 |
| Mythical Beast Medusa | `54965929` | [Scripts/c54965929.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c54965929.lua) | 1 |
| Floowandereeze &amp; Empen | `80611581` | [Scripts/c80611581.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c80611581.lua) | 1 |
| Millennium-Eyes Restrict | `41578483` | [Scripts/c41578483.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c41578483.lua) | 2 |
| Light and Darkness Dragonlord | `19652159` | [Scripts/c19652159.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c19652159.lua) | 1 |
| Dimension Reflector | `54297661` | [Scripts/c54297661.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c54297661.lua) | 2 |
| Cherubini, Ebon Angel of the Burning Abyss | `58699500` | [Scripts/c58699500.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c58699500.lua) | 1 |
| True Draco Apocalypse | `61529473` | [Scripts/c61529473.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c61529473.lua) | 1 |
| Vanquish Soul Dr. Mad Love | `29280200` | [Scripts/c29280200.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c29280200.lua) | 2 |
| Replicard LAD | `1665819` | [Scripts/c1665819.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c1665819.lua) | 1 |
| Victory Viper XX03 | `93130021` | [Scripts/c93130021.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c93130021.lua) | 3 |
| Power Capsule | `54289683` | [Scripts/c54289683.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c54289683.lua) | 3 |
| Superheavy Samurai Helper | `44891812` | [Scripts/c44891812.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c44891812.lua) | 1 |
| Number C104: Umbral Horror Masquerade Victory | `42396591` | [Scripts/c42396591.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c42396591.lua) | 1 |
| Galaxy Brave | `55168550` | [Scripts/c55168550.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c55168550.lua) | 1 |
| Psychic Commander | `21454943` | [Scripts/c21454943.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c21454943.lua) | 1 |
| Yosenju Oyam | `69838592` | [Scripts/c69838592.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c69838592.lua) | 1 |
| Malacoda, Netherlord of the Burning Abyss | `35330871` | [Scripts/c35330871.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c35330871.lua) | 1 |
| Scareclaw Sclash | `79552283` | [Scripts/c79552283.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c79552283.lua) | 1 |

:::

## Script Examples

### Duel Link Dragon, the Duel Dragon (`60025883`)

Source: [Scripts/c60025883.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c60025883.lua)

```lua
	return c:IsType(TYPE_SYNCHRO) and c:IsAbleToRemoveAsCost()
		and (c:IsSetCard(0xc2) or c:IsRace(RACE_DRAGON) and (c:IsLevel(7) or c:IsLevel(8)))
		and Duel.IsPlayerCanSpecialSummonMonster(tp,60025884,0,TYPES_TOKEN_MONSTER,c:GetAttack(),c:GetDefense(),c:GetLevel(),c:GetRace(),c:GetAttribute())
end
function c60025883.spcost(e,tp,eg,ep,ev,re,r,rp,chk)
```

### Gladiator Beast Gaiodiaz (`90957527`)

Source: [Scripts/c90957527.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c90957527.lua)

```lua
	local d=Duel.GetAttackTarget()
	if c==a then
		e:SetLabel(d:GetDefense())
		return c:IsRelateToBattle() and d:IsLocation(LOCATION_GRAVE) and d:IsType(TYPE_MONSTER)
	else
```

### Nemleria Louve (`57296396`)

Source: [Scripts/c57296396.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c57296396.lua)

```lua
end
function s.atkfilter(c)
	return c:IsFaceup() and (c:GetAttack()>0 or c:GetDefense()>0)
end
function s.stattg(e,tp,eg,ep,ev,re,r,rp,chk,chkc)
```
