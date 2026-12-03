# Card.GetLinkCode

## Signature

```lua
Card.GetLinkCode(Card c) -> int,...?
```

## Description

Returns c's Link Material codes: current code, second code when present, then EFFECT_ADD_LINK_CODE values.

## Parameters

- `c` `Card`

## Returns

- `int` - Current code.
- `...?` - Additional Link Material code values, if any.

## Source

- [`libcard.cpp:3443`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3443)
- [`Define/def.lua:121`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L121)

## Guided Examples

Learn how to use this function in context:

- [Link Procedure Guide](/learn/link-procedure)

## Used By

[Explore 19 Standard card scripts referencing `Card.GetLinkCode`](/tools/script-explorer?format=standard&mode=code&q=Card.GetLinkCode).

::: details Browse 19 matching cards

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Knightmare Unicorn | `38342335` | [Scripts/c38342335.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c38342335.lua) | 1 |
| Arcana Extra Joker | `64454614` | [Scripts/c64454614.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c64454614.lua) | 1 |
| Saryuja Skull Dread | `74997493` | [Scripts/c74997493.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c74997493.lua) | 1 |
| Artifact Dagda | `7480763` | [Scripts/c7480763.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c7480763.lua) | 1 |
| Knightmare Gryphon | `65330383` | [Scripts/c65330383.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c65330383.lua) | 1 |
| Dark Templar @Ignister | `97383507` | [Scripts/c97383507.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c97383507.lua) | 1 |
| Beat Cop from the Underworld | `99011763` | [Scripts/c99011763.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c99011763.lua) | 1 |
| Haggard Lizardose | `9763474` | [Scripts/c9763474.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c9763474.lua) | 1 |
| Knightmare Cerberus | `75452921` | [Scripts/c75452921.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c75452921.lua) | 1 |
| Black Luster Soldier - Soldier of Chaos | `49202162` | [Scripts/c49202162.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c49202162.lua) | 1 |
| Knightmare Phoenix | `2857636` | [Scripts/c2857636.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c2857636.lua) | 1 |
| Cross-Sheep | `50277355` | [Scripts/c50277355.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c50277355.lua) | 1 |
| Knightmare Goblin | `39064822` | [Scripts/c39064822.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c39064822.lua) | 1 |
| Ferocious Flame Swordsman | `98642179` | [Scripts/c98642179.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c98642179.lua) | 1 |
| Seraphim Papillion | `91140491` | [Scripts/c91140491.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c91140491.lua) | 1 |
| Shinobi Insect Hagakuremino | `70709488` | [Scripts/c70709488.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c70709488.lua) | 1 |
| Apollousa, Bow of the Goddess | `4280258` | [Scripts/c4280258.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c4280258.lua) | 1 |
| Barricadeborg Blocker | `13117073` | [Scripts/c13117073.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c13117073.lua) | 1 |
| Formud Skipper | `50366775` | [Scripts/c50366775.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c50366775.lua) | 1 |

:::

## Script Examples

### Knightmare Unicorn (`38342335`)

Source: [Scripts/c38342335.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c38342335.lua)

```lua
end
function c38342335.lcheck(g,lc)
	return g:GetClassCount(Card.GetLinkCode)==g:GetCount()
end
function c38342335.tdcon(e,tp,eg,ep,ev,re,r,rp)
```

### Arcana Extra Joker (`64454614`)

Source: [Scripts/c64454614.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c64454614.lua)

```lua
end
function c64454614.lcheck(g,lc)
	return g:GetClassCount(Card.GetLinkCode)==g:GetCount()
end
function c64454614.negfilter(c,g)
```

### Saryuja Skull Dread (`74997493`)

Source: [Scripts/c74997493.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c74997493.lua)

```lua
end
function c74997493.lcheck(g,lc)
	return g:GetClassCount(Card.GetLinkCode)==g:GetCount()
end
function c74997493.regcon(e,tp,eg,ep,ev,re,r,rp)
```
