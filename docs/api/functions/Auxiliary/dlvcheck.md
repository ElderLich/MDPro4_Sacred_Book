# Auxiliary.dlvcheck

## Signature

```lua
Auxiliary.dlvcheck(Group g) -> void
```

## Description

Returns true if every card in g has a different Level.

## Parameters

- `g` `Group`

## Source

- [`Utilities/utility.lua:1133`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Utilities/utility.lua#L1133)

## Used By

[Explore 11 Standard card scripts referencing `Auxiliary.dlvcheck`](/tools/script-explorer?format=standard&mode=code&q=Auxiliary.dlvcheck).

::: details Browse 11 matching cards

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Gouki Sheik Ogre | `7382007` | [Scripts/c7382007.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c7382007.lua) | 1 |
| Astrazma Urania | `18738846` | [Scripts/c18738846.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c18738846.lua) | 1 |
| Dogmatikaturgy | `42158279` | [Scripts/c42158279.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c42158279.lua) | 1 |
| Junk Speeder | `77075360` | [Scripts/c77075360.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c77075360.lua) | 1 |
| Royal Straight Slasher | `11020863` | [Scripts/c11020863.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c11020863.lua) | 2 |
| Bloom Harmonist the Melodious Composer | `34974462` | [Scripts/c34974462.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c34974462.lua) | 1 |
| Message in a Bottle | `97433739` | [Scripts/c97433739.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c97433739.lua) | 1 |
| Indulged Darklord | `82773292` | [Scripts/c82773292.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c82773292.lua) | 1 |
| Cybernetic Overflow | `82428674` | [Scripts/c82428674.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c82428674.lua) | 1 |
| Resonance Device | `26864586` | [Scripts/c26864586.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c26864586.lua) | 1 |
| Gouki Re-Match | `62376646` | [Scripts/c62376646.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c62376646.lua) | 1 |

:::

## Script Examples

### Gouki Sheik Ogre (`7382007`)

Source: [Scripts/c7382007.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c7382007.lua)

```lua
	if g:GetCount()==0 then return end
	Duel.Hint(HINT_SELECTMSG,tp,HINTMSG_SPSUMMON)
	local sg=g:SelectSubGroup(tp,aux.dlvcheck,false,1,ft)
	if Duel.SpecialSummon(sg,0,tp,tp,false,false,POS_FACEUP)~=0 then
		for tc in aux.Next(sg) do
```

### Astrazma Urania (`18738846`)

Source: [Scripts/c18738846.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c18738846.lua)

```lua
	local g=Duel.GetMatchingGroup(s.cfilter,tp,LOCATION_HAND,0,nil)
	Duel.Hint(HINT_SELECTMSG,tp,HINTMSG_CONFIRM)
	aux.GCheckAdditional=aux.dlvcheck
	local sg=g:SelectSubGroup(tp,aux.TRUE,false,1,ct)
	aux.GCheckAdditional=nil
```

### Dogmatikaturgy (`42158279`)

Source: [Scripts/c42158279.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c42158279.lua)

```lua
end
function c42158279.fselect(g)
	return aux.dlvcheck(g) and g:IsExists(c42158279.fcheck,1,nil,g)
end
function c42158279.fcheck(c,g)
```
