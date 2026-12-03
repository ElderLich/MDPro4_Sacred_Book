# Card.GetPreviousSequence

## Signature

```lua
Card.GetPreviousSequence(Card c) -> int
```

## Description

Returns c's previous sequence value.

## Parameters

- `c` `Card`

## Returns

- `int`

## Source

- [`libcard.cpp:3524`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3524)
- [`Define/def.lua:552`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L552)

## Used By

[Explore 59 Standard card scripts referencing `Card.GetPreviousSequence`](/tools/script-explorer?format=standard&mode=code&q=Card.GetPreviousSequence).

::: details Browse 24 matching cards

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Hojo the Vaylantz Warrior | `88919365` | [Scripts/c88919365.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c88919365.lua) | 1 |
| Arktos XII - Chronochasm Vaylantz | `50687050` | [Scripts/c50687050.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c50687050.lua) | 1 |
| Enlilgirsu, the Orcust Mekk-Knight | `74820316` | [Scripts/c74820316.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c74820316.lua) | 1 |
| Cyberse Contract Witch | `37458564` | [Scripts/c37458564.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c37458564.lua) | 1 |
| Cyberse Witch | `11674673` | [Scripts/c11674673.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c11674673.lua) | 1 |
| Neo Super Quantal Mech King Blaster Magna | `95493471` | [Scripts/c95493471.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c95493471.lua) | 1 |
| Zefra Metaltron | `85216896` | [Scripts/c85216896.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c85216896.lua) | 1 |
| Life Extreme | `36148308` | [Scripts/c36148308.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c36148308.lua) | 1 |
| Salamangreat Sunlight Wolf | `87871125` | [Scripts/c87871125.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c87871125.lua) | 1 |
| Firewall Dragon Singularity | `21637210` | [Scripts/c21637210.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c21637210.lua) | 1 |
| Ogdoadic Hollow | `96433300` | [Scripts/c96433300.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c96433300.lua) | 1 |
| Topologic Blaster Dragon | `30064423` | [Scripts/c30064423.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c30064423.lua) | 1 |
| Transcendosaurus Exaraptor | `56818742` | [Scripts/c56818742.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c56818742.lua) | 1 |
| Qliphort Genius | `22423493` | [Scripts/c22423493.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c22423493.lua) | 1 |
| Battle Shogun of the Six Samurai | `74752631` | [Scripts/c74752631.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c74752631.lua) | 1 |
| True Light | `62089826` | [Scripts/c62089826.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c62089826.lua) | 1 |
| Xtra HERO Wonder Driver | `1948619` | [Scripts/c1948619.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c1948619.lua) | 1 |
| Flash Charge Dragon | `95372220` | [Scripts/c95372220.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c95372220.lua) | 1 |
| Vaylantz Wave - Master Phase | `84281045` | [Scripts/c84281045.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c84281045.lua) | 1 |
| Subterror Behemoth Fiendess | `74937659` | [Scripts/c74937659.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c74937659.lua) | 1 |
| Tindangle Base Gardna | `94365540` | [Scripts/c94365540.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c94365540.lua) | 1 |
| Vaylantz Mad Marquess | `87897777` | [Scripts/c87897777.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c87897777.lua) | 1 |
| Vision HERO Minimum Ray | `61320914` | [Scripts/c61320914.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c61320914.lua) | 1 |
| Firewall Dragon | `5043010` | [Scripts/c5043010.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c5043010.lua) | 1 |

:::

## Script Examples

### Hojo the Vaylantz Warrior (`88919365`)

Source: [Scripts/c88919365.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c88919365.lua)

```lua
	local ph=Duel.GetCurrentPhase()
	return c:IsPreviousLocation(LOCATION_MZONE) and c:IsLocation(LOCATION_MZONE)
		and (c:GetPreviousSequence()~=c:GetSequence() or c:GetPreviousControler()~=tp)
		and ph~=PHASE_DAMAGE and ph~=PHASE_DAMAGE_CAL
end
```

### Arktos XII - Chronochasm Vaylantz (`50687050`)

Source: [Scripts/c50687050.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c50687050.lua)

```lua
function s.cfilter(c)
	return c:IsLocation(LOCATION_MZONE) and c:IsPreviousLocation(LOCATION_MZONE)
		and (c:GetPreviousSequence()~=c:GetSequence() or c:GetPreviousControler()~=c:GetControler())
end
function s.descon(e,tp,eg,ep,ev,re,r,rp)
```

### Enlilgirsu, the Orcust Mekk-Knight (`74820316`)

Source: [Scripts/c74820316.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c74820316.lua)

```lua
function s.regcon(e,tp,eg,ep,ev,re,r,rp)
	local c=e:GetHandler()
	return c:GetPreviousSequence()>4 and c:IsPreviousLocation(LOCATION_MZONE)
end
function s.regop(e,tp,eg,ep,ev,re,r,rp)
```
