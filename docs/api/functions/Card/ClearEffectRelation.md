# Card.ClearEffectRelation

## Signature

```lua
Card.ClearEffectRelation(Card c) -> void
```

## Description

Clears all effect relations currently stored on c.

## Parameters

- `c` `Card`

## Source

- [`libcard.cpp:3619`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3619)
- [`Define/def.lua:1167`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L1167)

## Used By

[Explore 1 Standard card script referencing `Card.ClearEffectRelation`](/tools/script-explorer?format=standard&mode=code&q=Card.ClearEffectRelation).

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Magical Hats | `81210420` | [Scripts/c81210420.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c81210420.lua) | 1 |

## Script Examples

### Magical Hats (`81210420`)

Source: [Scripts/c81210420.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c81210420.lua)

```lua
	if tc:IsFaceup() then
		Duel.ChangePosition(tc,POS_FACEDOWN_DEFENSE)
		tc:ClearEffectRelation()
	end
	local tg=sg:GetFirst()
```
