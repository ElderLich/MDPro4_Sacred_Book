# Card.GetReasonEffect

## Signature

```lua
Card.GetReasonEffect(Card c) -> Effect|nil
```

## Description

Returns c's current reason effect, or nil when no reason effect is recorded.

## Parameters

- `c` `Card`

## Returns

- `Effect|nil`

## Source

- [`libcard.cpp:3517`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3517)
- [`Define/def.lua:515`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L515)

## Used By

[Explore 55 Standard card scripts referencing `Card.GetReasonEffect`](/tools/script-explorer?format=standard&mode=code&q=Card.GetReasonEffect).

::: details Browse 24 matching cards

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| [Illusion of the Winter Raven Witch](/examples/cards/31321471) | `31321471` | [Scripts/c31321471.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c31321471.lua) | 2 |
| [Predaplant Bal Teah](/examples/cards/66787942) | `66787942` | [Scripts/c66787942.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c66787942.lua) | 1 |
| Abyss-steam | `63941169` | [Scripts/c63941169.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c63941169.lua) | 1 |
| Masked HERO Furnace | `58288218` | [Scripts/c58288218.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c58288218.lua) | 1 |
| Earthbound Servant Geo Gremlina | `33202303` | [Scripts/c33202303.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c33202303.lua) | 1 |
| Armed Rebeellion | `21056275` | [Scripts/c21056275.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c21056275.lua) | 1 |
| Numeron Chaos Ritual | `41850466` | [Scripts/c41850466.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c41850466.lua) | 1 |
| Unchained Soul Lord of Yama | `24269961` | [Scripts/c24269961.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c24269961.lua) | 1 |
| Tachyon Cloudragon | `72705654` | [Scripts/c72705654.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c72705654.lua) | 1 |
| Mirage Swordsman | `73936388` | [Scripts/c73936388.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c73936388.lua) | 1 |
| Cross Keeper | `40740224` | [Scripts/c40740224.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c40740224.lua) | 1 |
| Naturia Mole Cricket | `93454062` | [Scripts/c93454062.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c93454062.lua) | 1 |
| Predaprimitive | `89176044` | [Scripts/c89176044.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c89176044.lua) | 1 |
| Unchained Oni of Shara | `95136979` | [Scripts/c95136979.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c95136979.lua) | 1 |
| Amphibious Swarmship Amblowhale | `20665527` | [Scripts/c20665527.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c20665527.lua) | 1 |
| Salamangreat Bastella | `5266584` | [Scripts/c5266584.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c5266584.lua) | 1 |
| Sacred Fire King Garunix | `66431519` | [Scripts/c66431519.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c66431519.lua) | 1 |
| Redox, Dragon Ruler of Boulders | `90411554` | [Scripts/c90411554.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c90411554.lua) | 1 |
| Thousand Umbral Horror | `2932235` | [Scripts/c2932235.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c2932235.lua) | 1 |
| The Abyss Dragon Swordsoul | `5141117` | [Scripts/c5141117.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c5141117.lua) | 1 |
| Geistgrinder Golem | `26913989` | [Scripts/c26913989.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c26913989.lua) | 1 |
| Blackwing - Shamal the Sandstorm | `8571567` | [Scripts/c8571567.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c8571567.lua) | 1 |
| Maiden of White | `17947697` | [Scripts/c17947697.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c17947697.lua) | 1 |
| Dillingerous Dragon | `23732205` | [Scripts/c23732205.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c23732205.lua) | 1 |

:::

## Script Examples

### Illusion of the Winter Raven Witch (`31321471`)

Source: [Scripts/c31321471.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c31321471.lua)

```lua
	local de,dp=Duel.GetChainInfo(ev,CHAININFO_DISABLE_REASON,CHAININFO_DISABLE_PLAYER)
	return rp==tp and de and dp==1-tp and re:IsHasType(EFFECT_TYPE_ACTIVATE)
		and e:GetHandler()==re:GetHandler() and e:GetHandler():GetReasonEffect()==de
end
function s.setcon2(e,tp,eg,ep,ev,re,r,rp)
```

### Predaplant Bal Teah (`66787942`)

Source: [Scripts/c66787942.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c66787942.lua)

```lua
end
function s.spfilter2(c,tp,se)
	return c:IsControler(tp) and (se==nil or c:GetReasonEffect()~=se)
end
function s.spcon2(e,tp,eg,ep,ev,re,r,rp)
```

### Abyss-steam (`63941169`)

Source: [Scripts/c63941169.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c63941169.lua)

```lua
		and c:IsPreviousPosition(POS_FACEUP) and c:IsPreviousControler(tp)
		and c:GetPreviousAttributeOnField()&ATTRIBUTE_WATER~=0
		and c:IsPreviousLocation(LOCATION_MZONE) and (se==nil or c:GetReasonEffect()~=se)
end
function s.thcon(e,tp,eg,ep,ev,re,r,rp)
```
