# Auxiliary.covcheck

## Signature

```lua
Auxiliary.covcheck(Card c) -> bool|nil
```

## Description

Returns true for a printed Monster Card, or for a non-monster whose recorded Special Summon reason effect belongs to itself. Used when deciding whether an original-value calculation remains meaningful after a self-summoned Trap leaves the field.

## Parameters

- `c` `Card`

## Returns

- `bool|nil` - May return nil when there is no recorded Special Summon reason effect; use as a predicate.

## Source

- [`Utilities/utility.lua:2070`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Utilities/utility.lua#L2070)

## Used By

[Explore 8 Standard card scripts referencing `Auxiliary.covcheck`](/tools/script-explorer?format=standard&mode=code&q=Auxiliary.covcheck).

::: details Browse 8 matching cards

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| [Stratiae the Stratasmasher Dino](/examples/cards/3841104) | `3841104` | [Scripts/c3841104.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c3841104.lua) | 1 |
| Cerynemesia, Mystical Beast of the Forest | `43632709` | [Scripts/c43632709.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c43632709.lua) | 1 |
| Attribute Rejection | `87465873` | [Scripts/c87465873.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c87465873.lua) | 1 |
| Cubic Dimension | `31878592` | [Scripts/c31878592.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c31878592.lua) | 1 |
| Dark Time Wizard | `40235813` | [Scripts/c40235813.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c40235813.lua) | 1 |
| The Sun God Leading Down into Darkness | `85804398` | [Scripts/c85804398.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c85804398.lua) | 1 |
| Arcana Force XII - The Hangman | `72321198` | [Scripts/c72321198.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c72321198.lua) | 2 |
| Exodia the Obliterator | `91583378` | [Scripts/c91583378.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c91583378.lua) | 1 |

:::

## Script Examples

### Stratiae the Stratasmasher Dino (`3841104`)

Source: [Scripts/c3841104.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c3841104.lua)

```lua
	local atk=0
	for tc in aux.Next(g) do
		if tc:IsLinkRace(RACE_DINOSAUR) and aux.covcheck(tc) then
			local tatk=tc:GetTextAttack()
			if tatk>0 then atk=atk+tatk end
```

### Cerynemesia, Mystical Beast of the Forest (`43632709`)

Source: [Scripts/c43632709.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c43632709.lua)

```lua
function s.rmfilter(c,e,tp)
	return c:IsFaceupEx() and c:IsRace(RACE_BEAST) and c:IsAbleToRemoveAsCost()
		and Duel.GetMZoneCount(tp,c)>0 and (not c:IsLocation(LOCATION_MZONE) or aux.covcheck(c))
		and Duel.IsExistingMatchingCard(s.spfilter,tp,LOCATION_DECK+LOCATION_GRAVE,0,1,nil,e,tp,c:GetOriginalLevel())
end
```

### Attribute Rejection (`87465873`)

Source: [Scripts/c87465873.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c87465873.lua)

```lua
function s.tgfilter(c)
	return c:IsFaceupEx() and (c:IsRace(RACE_ZOMBIE) or c:IsAttribute(ATTRIBUTE_DARK)) and c:IsAbleToGrave()
		and aux.covcheck(c) and c:GetTextAttack()>0
end
function s.target(e,tp,eg,ep,ev,re,r,rp,chk,chkc)
```
