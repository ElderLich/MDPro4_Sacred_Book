# Duel.CheckChainTarget

## Signature

```lua
Duel.CheckChainTarget(int chainc, Card c) -> bool
```

## Description

Checks whether c is a valid card related to chainc.

## Parameters

- `chainc` `int`
- `c` `Card`

## Returns

- `bool`

## Source

- [`libduel.cpp:5068`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L5068)
- [`Define/def.lua:3479`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L3479)

## Guided Examples

Learn how to use this function in context:

- [Targeting Flow](/learn/targeting-flow)

## Used By

[Explore 10 Standard card scripts referencing `Duel.CheckChainTarget`](/tools/script-explorer?format=standard&mode=code&q=Duel.CheckChainTarget).

::: details Browse 10 matching cards

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Dyna Tank | `75780818` | [Scripts/c75780818.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c75780818.lua) | 1 |
| Mermail Abysstrite | `59170782` | [Scripts/c59170782.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c59170782.lua) | 2 |
| Blackwing Tamer - Obsidian Hawk Joe | `81983656` | [Scripts/c81983656.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c81983656.lua) | 1 |
| Subterror Nemesis Defender | `68823957` | [Scripts/c68823957.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c68823957.lua) | 1 |
| Cairngorgon, Antiluminescent Knight | `21501505` | [Scripts/c21501505.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c21501505.lua) | 1 |
| Shift | `59560625` | [Scripts/c59560625.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c59560625.lua) | 1 |
| Kagemusha of the Six Samurai | `1498130` | [Scripts/c1498130.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c1498130.lua) | 1 |
| Remote Revenge | `61656650` | [Scripts/c61656650.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c61656650.lua) | 2 |
| Fiend's Hand Mirror | `58607704` | [Scripts/c58607704.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c58607704.lua) | 1 |
| Fairy's Hand Mirror | `17653779` | [Scripts/c17653779.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c17653779.lua) | 1 |

:::

## Script Examples

### Dyna Tank (`75780818`)

Source: [Scripts/c75780818.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c75780818.lua)

```lua
end
function s.cefilter(c,ct)
	return Duel.CheckChainTarget(ct,c)
end
function s.cetg(e,tp,eg,ep,ev,re,r,rp,chk,chkc)
```

### Mermail Abysstrite (`59170782`)

Source: [Scripts/c59170782.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c59170782.lua)

```lua
	local c=e:GetHandler()
	if tc==c or tc:IsControler(1-tp) or tc:IsFacedown() or not tc:IsLocation(LOCATION_MZONE) or not tc:IsSetCard(0x74) then return false end
	return Duel.CheckChainTarget(ev,c)
end
function c59170782.tgop1(e,tp,eg,ep,ev,re,r,rp)
```

### Blackwing Tamer - Obsidian Hawk Joe (`81983656`)

Source: [Scripts/c81983656.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c81983656.lua)

```lua
end
function c81983656.cefilter(c,ct)
	return c:IsFaceup() and c:IsSetCard(0x33) and Duel.CheckChainTarget(ct,c)
end
function c81983656.cetg(e,tp,eg,ep,ev,re,r,rp,chk,chkc)
```
