# Auxiliary.AddFusionProcCodeFunRep

## Signature

```lua
Auxiliary.AddFusionProcCodeFunRep(Card c, int|table code1, function|table f, int minc, int maxc, bool sub, bool insf) -> void
```

## Description

Registers a Fusion procedure requiring code1 plus between minc and maxc materials that satisfy f.

## Parameters

- `c` `Card`
- `code1` `int|table`
- `f` `function|table`
- `minc` `int`
- `maxc` `int`
- `sub` `bool`
- `insf` `bool`

## Source

- [`Utilities/procedure.lua:1319`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Utilities/procedure.lua#L1319)

## Used By

[Explore 10 Standard card scripts referencing `Auxiliary.AddFusionProcCodeFunRep`](/tools/script-explorer?format=standard&mode=code&q=Auxiliary.AddFusionProcCodeFunRep).

::: details Browse 10 matching cards

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Cyberse Clock Dragon | `42717221` | [Scripts/c42717221.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c42717221.lua) | 1 |
| Gold Pride - Pin Baller | `28497830` | [Scripts/c28497830.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c28497830.lua) | 1 |
| Clorless, Chaos King of Dark World | `22723778` | [Scripts/c22723778.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c22723778.lua) | 1 |
| Alba-Lenatus the Abyss Dragon | `3410461` | [Scripts/c3410461.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c3410461.lua) | 1 |
| Veidos the Dragon of Endless Darkness | `8540986` | [Scripts/c8540986.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c8540986.lua) | 1 |
| Frightfur Tiger | `464362` | [Scripts/c464362.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c464362.lua) | 1 |
| Chimera the Illusion Beast | `38264974` | [Scripts/c38264974.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c38264974.lua) | 1 |
| Chimeratech Overdragon | `64599569` | [Scripts/c64599569.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c64599569.lua) | 1 |
| Chimeratech Fortress Dragon | `79229522` | [Scripts/c79229522.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c79229522.lua) | 1 |
| Frightfur Wolf | `11039171` | [Scripts/c11039171.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c11039171.lua) | 1 |

:::

## Script Examples

### Cyberse Clock Dragon (`42717221`)

Source: [Scripts/c42717221.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c42717221.lua)

```lua
	--fusion material
	c:EnableReviveLimit()
	aux.AddFusionProcCodeFunRep(c,21830679,aux.FilterBoolFunction(Card.IsFusionType,TYPE_LINK),1,127,true,true)
	--mill + atk
	local e1=Effect.CreateEffect(c)
```

### Gold Pride - Pin Baller (`28497830`)

Source: [Scripts/c28497830.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c28497830.lua)

```lua
	c:EnableReviveLimit()
	--material
	aux.AddFusionProcCodeFunRep(c,92003832,aux.FilterBoolFunction(Card.IsFusionSetCard,0x192),1,127,true,true)
	--equip
	local e1=Effect.CreateEffect(c)
```

### Clorless, Chaos King of Dark World (`22723778`)

Source: [Scripts/c22723778.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c22723778.lua)

```lua
	c:EnableReviveLimit()
	--material
	aux.AddFusionProcCodeFunRep(c,99458769,aux.FilterBoolFunction(Card.IsRace,RACE_FIEND),2,127,true,true)
	--des
	local e1=Effect.CreateEffect(c)
```
