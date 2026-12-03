# Card.IsRelateToBattle

## Signature

```lua
Card.IsRelateToBattle(Card c) -> bool
```

## Description

Checks whether c is still related to the current battle, usually during the Damage Step or shortly after damage calculation.

## Parameters

- `c` `Card`

## Returns

- `bool`

## Source

- [`libcard.cpp:3623`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3623)
- [`Define/def.lua:1197`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L1197)

## Guided Examples

Learn how to use this function in context:

- [Battle Participants And Timing](/learn/battle-participants-and-timing)

## Used By

[Explore 572 Standard card scripts referencing `Card.IsRelateToBattle`](/tools/script-explorer?format=standard&mode=code&q=Card.IsRelateToBattle).

::: details Browse 24 matching cards

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| [Goyo Emperor](/examples/cards/59255742) | `59255742` | [Scripts/c59255742.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c59255742.lua) | 1 |
| [Light End Sublimation Dragon](/examples/cards/35614780) | `35614780` | [Scripts/c35614780.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c35614780.lua) | 1 |
| [Converging Wishes](/examples/cards/20007374) | `20007374` | [Scripts/c20007374.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c20007374.lua) | 1 |
| Amazoness Swordmaster | `90139089` | [Scripts/c90139089.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c90139089.lua) | 1 |
| Trirealm Rift Verdict | `65195679` | [Scripts/c65195679.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c65195679.lua) | 2 |
| Amazoness Spellcaster - Forbidden Spell Dance | `70612015` | [Scripts/c70612015.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c70612015.lua) | 2 |
| Sea Stealth Attack | `19089195` | [Scripts/c19089195.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c19089195.lua) | 1 |
| Performapal Odd-Eyes Dissolver | `46136942` | [Scripts/c46136942.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c46136942.lua) | 1 |
| Number 99: Utopia Dragonar | `95134948` | [Scripts/c95134948.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c95134948.lua) | 1 |
| Nirvana High Paladin | `80896940` | [Scripts/c80896940.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c80896940.lua) | 1 |
| Favorite Hero | `11881272` | [Scripts/c11881272.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c11881272.lua) | 1 |
| Arcana Force EX - The Light Ruler | `5861892` | [Scripts/c5861892.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c5861892.lua) | 1 |
| Galaxy-Eyes Photon Dragon | `93717133` | [Scripts/c93717133.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c93717133.lua) | 1 |
| Gladiator Beast Gaiodiaz | `90957527` | [Scripts/c90957527.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c90957527.lua) | 2 |
| Chevreuil, Hunting Scout of the Deep Forest | `13023431` | [Scripts/c13023431.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c13023431.lua) | 1 |
| Vulcan Dragni the Cubic King | `77387463` | [Scripts/c77387463.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c77387463.lua) | 1 |
| X-Saber Gottoms | `8252010` | [Scripts/c8252010.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c8252010.lua) | 1 |
| Shura the Combat Star | `32615065` | [Scripts/c32615065.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c32615065.lua) | 2 |
| Megaroid City | `44139064` | [Scripts/c44139064.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c44139064.lua) | 1 |
| Mechanical Mechanic | `22106558` | [Scripts/c22106558.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c22106558.lua) | 1 |
| Gilti-Gearfried the Magical Steel Knight | `49161188` | [Scripts/c49161188.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c49161188.lua) | 1 |
| Blue-Eyes Toon Ultimate Dragon | `71808988` | [Scripts/c71808988.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c71808988.lua) | 1 |
| Mirror Barrier | `95915457` | [Scripts/c95915457.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c95915457.lua) | 3 |
| Speedroid Colonel Clackers | `65155517` | [Scripts/c65155517.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c65155517.lua) | 1 |

:::

## Script Examples

### Goyo Emperor (`59255742`)

Source: [Scripts/c59255742.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c59255742.lua)

```lua
	local c=e:GetHandler()
	local bc=c:GetBattleTarget()
	if not c:IsRelateToBattle() or c:IsFacedown() then return false end
	return bc:IsLocation(LOCATION_GRAVE) and bc:IsType(TYPE_MONSTER)
end
```

### Light End Sublimation Dragon (`35614780`)

Source: [Scripts/c35614780.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c35614780.lua)

```lua
		e2:SetCode(EFFECT_UPDATE_DEFENSE)
		c:RegisterEffect(e2)
		if not c:IsHasEffect(EFFECT_REVERSE_UPDATE) and bc:IsControler(1-tp) and bc:IsFaceup() and bc:IsRelateToBattle() then
			local e3=Effect.CreateEffect(c)
			e3:SetType(EFFECT_TYPE_SINGLE)
```

### Converging Wishes (`20007374`)

Source: [Scripts/c20007374.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c20007374.lua)

```lua
	local c=e:GetHandler()
	local ec=c:GetEquipTarget()
	if not ec:IsRelateToBattle() then return end
	Duel.ChainAttack()
	local e1=Effect.CreateEffect(c)
```
