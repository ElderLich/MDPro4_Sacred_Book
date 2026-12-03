# Card.IsCanTurnSet

## Signature

```lua
Card.IsCanTurnSet(Card c) -> bool
```

## Description

Checks whether c can be turned face-down by the current reason player.
The core returns false for Link Monsters, Tokens, already face-down cards, and cards or players affected by EFFECT_CANNOT_TURN_SET.

## Parameters

- `c` `Card` - Card checked for whether it can be turned face-down.

## Returns

- `bool` - True if c can be turned face-down by the current reason player.

## Source

- [`libcard.cpp:3692`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3692)
- [`Define/def.lua:1645`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L1645)

## Guided Examples

Learn how to use this function in context:

- [Battle Position Effects](/learn/battle-position-effects)
- [First Scripts To Study](/learn/first-scripts)

## Used By

[Explore 184 Standard card scripts referencing `Card.IsCanTurnSet`](/tools/script-explorer?format=standard&mode=code&q=Card.IsCanTurnSet).

::: details Browse 24 matching cards

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| [Salamandra with Chain](/examples/cards/62091148) | `62091148` | [Scripts/c62091148.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c62091148.lua) | 1 |
| [Regenesis Birth](/examples/cards/27781371) | `27781371` | [Scripts/c27781371.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c27781371.lua) | 1 |
| Enneacraft - Atori.MAR | `54842941` | [Scripts/c54842941.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c54842941.lua) | 1 |
| Chaos Magical Hats | `2372506` | [Scripts/c2372506.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c2372506.lua) | 1 |
| Magical Hats | `81210420` | [Scripts/c81210420.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c81210420.lua) | 1 |
| Ghostrick Garden | `91488070` | [Scripts/c91488070.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c91488070.lua) | 2 |
| Scrap-Iron Sacred Statue | `85520170` | [Scripts/c85520170.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c85520170.lua) | 1 |
| Audhumla, Progenitor of the Frozen Expanse | `52245126` | [Scripts/c52245126.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c52245126.lua) | 1 |
| First Penguin | `12975671` | [Scripts/c12975671.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c12975671.lua) | 1 |
| King's Resonance | `17269895` | [Scripts/c17269895.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c17269895.lua) | 1 |
| Clown Crew Flair | `42759961` | [Scripts/c42759961.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c42759961.lua) | 1 |
| Zenet-Nakhte Sphinx | `47095439` | [Scripts/c47095439.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c47095439.lua) | 1 |
| Destined Duel | `48128081` | [Scripts/c48128081.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c48128081.lua) | 1 |
| Abyss of the Sacred Beasts | `86132414` | [Scripts/c86132414.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c86132414.lua) | 1 |
| Ghostrick Spunkie | `65116919` | [Scripts/c65116919.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c65116919.lua) | 1 |
| Tri-Brigade Arms Mouser | `33781156` | [Scripts/c33781156.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c33781156.lua) | 1 |
| Enneacraft Reset | `19504025` | [Scripts/c19504025.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c19504025.lua) | 1 |
| Dreaming Reality of Nemleria, Realized | `16893370` | [Scripts/c16893370.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c16893370.lua) | 1 |
| Ninjitsu Art Notebook of Mystery | `95545183` | [Scripts/c95545183.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c95545183.lua) | 1 |
| Ultimate Conductor Tyranno | `18940556` | [Scripts/c18940556.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c18940556.lua) | 1 |
| Akasuna the Battle Ashtra | `38331244` | [Scripts/c38331244.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c38331244.lua) | 1 |
| Ghostrick Master Alucard | `54083371` | [Scripts/c54083371.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c54083371.lua) | 1 |
| Lavalval Salamander | `67797569` | [Scripts/c67797569.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c67797569.lua) | 1 |
| Centaur Mina | `33129626` | [Scripts/c33129626.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c33129626.lua) | 1 |

:::

## Script Examples

### Salamandra with Chain (`62091148`)

Source: [Scripts/c62091148.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c62091148.lua)

```lua
end
function s.posfilter(c)
	return c:IsType(TYPE_EFFECT) and c:IsFaceup() and c:IsCanTurnSet()
end
function s.operation(e,tp,eg,ep,ev,re,r,rp)
```

### Regenesis Birth (`27781371`)

Source: [Scripts/c27781371.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c27781371.lua)

```lua
end
function s.posfilter(c)
	return c:IsFaceup() and c:IsCanTurnSet()
end
function s.postg(e,tp,eg,ep,ev,re,r,rp,chk,chkc)
```

### Enneacraft - Atori.MAR (`54842941`)

Source: [Scripts/c54842941.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c54842941.lua)

```lua
end
function s.posfilter(c)
	return c:IsFaceup() and c:IsCanTurnSet()
end
function s.postg(e,tp,eg,ep,ev,re,r,rp,chk)
```
