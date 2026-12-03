# Card.IsLinkState

## Signature

```lua
Card.IsLinkState(Card c) -> bool
```

## Description

Checks whether c is currently in linked state.

## Parameters

- `c` `Card`

## Returns

- `bool`

## Source

- [`libcard.cpp:3479`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3479)
- [`Define/def.lua:309`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L309)

## Used By

[Explore 17 Standard card scripts referencing `Card.IsLinkState`](/tools/script-explorer?format=standard&mode=code&q=Card.IsLinkState).

::: details Browse 17 matching cards

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Ars Magna Elfnote | `23133136` | [Scripts/c23133136.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c23133136.lua) | 1 |
| Ars Magna DoomZ | `96749437` | [Scripts/c96749437.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c96749437.lua) | 1 |
| Ars Magna Artmage | `60344723` | [Scripts/c60344723.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c60344723.lua) | 1 |
| Knightmare Gryphon | `65330383` | [Scripts/c65330383.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c65330383.lua) | 1 |
| Sunseed Shadow | `30013902` | [Scripts/c30013902.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c30013902.lua) | 1 |
| Longirsu, the Orcust Orchestrator | `76145142` | [Scripts/c76145142.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c76145142.lua) | 2 |
| Orcustrion | `3134857` | [Scripts/c3134857.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c3134857.lua) | 2 |
| Codebreaker Virus Berserker | `48736598` | [Scripts/c48736598.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c48736598.lua) | 1 |
| Full Active Duplex | `4483598` | [Scripts/c4483598.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c4483598.lua) | 1 |
| World Legacy's Heart | `97648103` | [Scripts/c97648103.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c97648103.lua) | 1 |
| World Chalice Guardragon | `84899094` | [Scripts/c84899094.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c84899094.lua) | 1 |
| SIMM Tablir | `67218327` | [Scripts/c67218327.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c67218327.lua) | 1 |
| Tri-Brigade Rendezvous | `96378317` | [Scripts/c96378317.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c96378317.lua) | 2 |
| Geonator Transverser | `52119435` | [Scripts/c52119435.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c52119435.lua) | 1 |
| Cynet Storm | `42461852` | [Scripts/c42461852.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c42461852.lua) | 1 |
| Break Off Trap Hole | `56526564` | [Scripts/c56526564.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c56526564.lua) | 1 |
| Pentestag | `72336818` | [Scripts/c72336818.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c72336818.lua) | 1 |

:::

## Script Examples

### Ars Magna Elfnote (`23133136`)

Source: [Scripts/c23133136.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c23133136.lua)

```lua
end
function s.atktg(e,c)
	return c:IsLinkState()
end
function s.atkfilter(c)
```

### Ars Magna DoomZ (`96749437`)

Source: [Scripts/c96749437.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c96749437.lua)

```lua
end
function s.immtg(e,c)
	return c:IsLinkState() and not e:GetHandler():IsStatus(STATUS_BATTLE_RESULT)
end
function s.tdcon1(e,tp,eg,ep,ev,re,r,rp)
```

### Ars Magna Artmage (`60344723`)

Source: [Scripts/c60344723.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c60344723.lua)

```lua
end
function s.tgtg(e,c)
	return c:IsLinkState()
end
function s.thcon1(e,tp,eg,ep,ev,re,r,rp)
```
