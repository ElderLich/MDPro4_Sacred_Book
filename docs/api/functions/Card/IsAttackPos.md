# Card.IsAttackPos

## Signature

```lua
Card.IsAttackPos(Card c) -> bool
```

## Description

Checks whether c's current position contains POS_ATTACK.

## Parameters

- `c` `Card`

## Returns

- `bool`

## Source

- [`libcard.cpp:3660`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3660)
- [`Define/def.lua:1442`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L1442)

## Used By

[Explore 155 Standard card scripts referencing `Card.IsAttackPos`](/tools/script-explorer?format=standard&mode=code&q=Card.IsAttackPos).

::: details Browse 24 matching cards

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Lancea, Ancestral Dragon of the Ice Mountain | `96402918` | [Scripts/c96402918.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c96402918.lua) | 1 |
| Floowandereeze &amp; Empen | `80611581` | [Scripts/c80611581.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c80611581.lua) | 1 |
| Angry Burger | `28306253` | [Scripts/c28306253.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c28306253.lua) | 1 |
| Hushed Psychic Cleric | `25343017` | [Scripts/c25343017.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c25343017.lua) | 2 |
| Buerillabaisse de Nouvelles | `26223582` | [Scripts/c26223582.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c26223582.lua) | 1 |
| Baelgrill de Nouvelles | `88890658` | [Scripts/c88890658.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c88890658.lua) | 1 |
| Goblin Freefall Squad | `85123771` | [Scripts/c85123771.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c85123771.lua) | 2 |
| The Phantom Knights of Umbrage Veil | `85257384` | [Scripts/c85257384.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c85257384.lua) | 1 |
| Vylon Disigma | `39987164` | [Scripts/c39987164.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c39987164.lua) | 2 |
| Dillingerous Dragon | `23732205` | [Scripts/c23732205.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c23732205.lua) | 1 |
| Dinowrestler King T Wrextle | `77967790` | [Scripts/c77967790.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c77967790.lua) | 3 |
| Balameuniere de Nouvelles | `52495649` | [Scripts/c52495649.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c52495649.lua) | 1 |
| Layer 19 "Sudden Incursion! Super Quantum Black!!" | `98349765` | [Scripts/c98349765.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c98349765.lua) | 2 |
| Crossroad Sonic Chick | `80054655` | [Scripts/c80054655.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c80054655.lua) | 1 |
| Protecting Spirit Loagaeth | `84339249` | [Scripts/c84339249.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c84339249.lua) | 1 |
| Morphtronic Converter | `90659259` | [Scripts/c90659259.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c90659259.lua) | 3 |
| Phantasm Spiral Crash | `48308134` | [Scripts/c48308134.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c48308134.lua) | 1 |
| Stare of the Snake Hair | `54077752` | [Scripts/c54077752.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c54077752.lua) | 1 |
| Foie Glasya de Nouvelles | `15001940` | [Scripts/c15001940.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c15001940.lua) | 1 |
| Ace★Spades Speculation | `10796448` | [Scripts/c10796448.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c10796448.lua) | 2 |
| Confiras de Nouvelles | `53618197` | [Scripts/c53618197.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c53618197.lua) | 1 |
| Shell Knight | `10163855` | [Scripts/c10163855.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c10163855.lua) | 1 |
| Scarred Dragon Archfiend | `87451661` | [Scripts/c87451661.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c87451661.lua) | 1 |
| Puppet Rook | `77590412` | [Scripts/c77590412.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c77590412.lua) | 2 |

:::

## Script Examples

### Lancea, Ancestral Dragon of the Ice Mountain (`96402918`)

Source: [Scripts/c96402918.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c96402918.lua)

```lua
end
function s.posfilter(c)
	return c:IsAttackPos() and c:IsCanChangePosition()
end
function s.spop1(e,tp,eg,ep,ev,re,r,rp)
```

### Floowandereeze & Empen (`80611581`)

Source: [Scripts/c80611581.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c80611581.lua)

```lua
	local rc=re:GetHandler()
	return rc:IsLocation(LOCATION_MZONE) and re:IsActiveType(TYPE_MONSTER)
		and rc:IsAttackPos() and rc:IsSummonType(SUMMON_TYPE_SPECIAL)
end
function c80611581.atkcon(e,tp,eg,ep,ev,re,r,rp)
```

### Angry Burger (`28306253`)

Source: [Scripts/c28306253.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c28306253.lua)

```lua
end
function s.relfilter(c,tp,chk)
	return c:IsReleasableByEffect() and c:IsAttackPos()
		and (not chk or Duel.GetMZoneCount(tp,c)>0)
end
```
