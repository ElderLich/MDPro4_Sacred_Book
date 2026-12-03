# Duel.ChangePosition

## Signature

```lua
Duel.ChangePosition(Card|Group targets, int au, [int ad], [int du], [int dd], [bool noflip]) -> int
```

## Description

Changes the battle position of targets and returns the number of cards whose position actually changed.
The position arguments map by current position: au for face-up Attack Position, ad for face-down Attack Position, du for face-up Defense Position, and dd for face-down Defense Position. Omitted values use au.

## How To Use It

Use this when an effect changes battle position during resolution.

The short form changes every target to the same position:

```lua
if tc:IsRelateToEffect(e) then
    Duel.ChangePosition(tc,POS_FACEUP_DEFENSE)
end
```

For mixed current positions, pass the destination for face-up Attack, face-down Attack, face-up Defense, and face-down Defense in that order. MDPro4's core does not read the old seventh `setavailable` argument.

## Related Functions

- [Card.IsCanChangePosition](/api/functions/Card/IsCanChangePosition)
- [Card.IsPosition](/api/functions/Card/IsPosition)

## Parameters

- `targets` `Card|Group`
- `au` `int`
- `ad` `int` optional - default: au
- `du` `int` optional - default: au
- `dd` `int` optional - default: au
- `noflip` `bool` optional - default: false

## Returns

- `int`

## Source

- [`libduel.cpp:4884`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L4884)
- [`Define/def.lua:2141`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L2141)

## Guided Examples

Learn how to use this function in context:

- [Methods for Affecting Cards](/learn/affecting-cards)
- [Battle Position Effects](/learn/battle-position-effects)
- [Write Your First Custom Card](/learn/first-custom-card)
- [First Scripts To Study](/learn/first-scripts)
- [Quick-Play Spells](/learn/quick-play-spells)

## Used By

[Explore 527 Standard card scripts referencing `Duel.ChangePosition`](/tools/script-explorer?format=standard&mode=code&q=Duel.ChangePosition).

::: details Browse 24 matching cards

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| [Salamandra with Chain](/examples/cards/62091148) | `62091148` | [Scripts/c62091148.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c62091148.lua) | 1 |
| [Deftero Enneacraft - "alazoneIA"](/examples/cards/92171126) | `92171126` | [Scripts/c92171126.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c92171126.lua) | 1 |
| [Enneacraft - Asta.PIXEA](/examples/cards/28454232) | `28454232` | [Scripts/c28454232.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c28454232.lua) | 1 |
| [Enneacraft - Archa.TAIL](/examples/cards/81237046) | `81237046` | [Scripts/c81237046.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c81237046.lua) | 1 |
| [Enneacraft - Atil.SPIA](/examples/cards/71801447) | `71801447` | [Scripts/c71801447.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c71801447.lua) | 1 |
| [Enneacraft - Aiza.LEON](/examples/cards/82359538) | `82359538` | [Scripts/c82359538.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c82359538.lua) | 1 |
| [Regenesis Birth](/examples/cards/27781371) | `27781371` | [Scripts/c27781371.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c27781371.lua) | 1 |
| [Recette de Viande (Meat Recipe)](/examples/cards/14166715) | `14166715` | [Scripts/c14166715.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c14166715.lua) | 1 |
| Enneacraft - Atori.MAR | `54842941` | [Scripts/c54842941.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c54842941.lua) | 2 |
| Chaos Magical Hats | `2372506` | [Scripts/c2372506.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c2372506.lua) | 1 |
| Magical Hats | `81210420` | [Scripts/c81210420.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c81210420.lua) | 1 |
| Power Tool Braver Dragon | `63265554` | [Scripts/c63265554.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c63265554.lua) | 1 |
| Ghostrick Garden | `91488070` | [Scripts/c91488070.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c91488070.lua) | 1 |
| Mimighoul Maker | `13204145` | [Scripts/c13204145.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c13204145.lua) | 3 |
| Scrap-Iron Sacred Statue | `85520170` | [Scripts/c85520170.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c85520170.lua) | 1 |
| Ekto Enneacraft - "tromarIA" | `29570824` | [Scripts/c29570824.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c29570824.lua) | 1 |
| Enato Enneacraft - "oknirIA" | `55965529` | [Scripts/c55965529.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c55965529.lua) | 1 |
| Audhumla, Progenitor of the Frozen Expanse | `52245126` | [Scripts/c52245126.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c52245126.lua) | 1 |
| Trito Enneacraft - "exapatisIA" | `44716748` | [Scripts/c44716748.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c44716748.lua) | 1 |
| Proto Enneacraft - "orgIA" | `56187077` | [Scripts/c56187077.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c56187077.lua) | 1 |
| Enneacraft Reverth | `80015408` | [Scripts/c80015408.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c80015408.lua) | 1 |
| First Penguin | `12975671` | [Scripts/c12975671.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c12975671.lua) | 1 |
| Ghostrick Art | `27872075` | [Scripts/c27872075.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c27872075.lua) | 1 |
| Arbitration of White | `57964143` | [Scripts/c57964143.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c57964143.lua) | 1 |

:::

## Script Examples

### Salamandra with Chain (`62091148`)

Source: [Scripts/c62091148.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c62091148.lua)

```lua
			Duel.HintSelection(g)
			local tc2=g:GetFirst()
			Duel.ChangePosition(tc2,POS_FACEDOWN_DEFENSE)
		end
	else
```

### Deftero Enneacraft - "alazoneIA" (`92171126`)

Source: [Scripts/c92171126.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c92171126.lua)

```lua
function s.thcost2(e,tp,eg,ep,ev,re,r,rp,chk)
	if chk==0 then return true end
	Duel.ChangePosition(e:GetHandler(),POS_FACEUP_DEFENSE)
end
function s.thfilter2(c)
```

### Enneacraft - Asta.PIXEA (`28454232`)

Source: [Scripts/c28454232.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c28454232.lua)

```lua
function s.discost(e,tp,eg,ep,ev,re,r,rp,chk)
	if chk==0 then return true end
	Duel.ChangePosition(e:GetHandler(),POS_FACEUP_DEFENSE)
end
function s.distg(e,tp,eg,ep,ev,re,r,rp,chk)
```
