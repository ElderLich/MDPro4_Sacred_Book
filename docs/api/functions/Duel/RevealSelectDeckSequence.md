# Duel.RevealSelectDeckSequence

## Signature

```lua
Duel.RevealSelectDeckSequence([bool enabled]) -> void
```

## Description

Enables showing the real sequence when selecting cards from the Deck.

## Parameters

- `enabled` `bool` optional - default: true

## Source

- [`libduel.cpp:4918`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L4918)
- [`Define/def.lua:2388`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L2388)

## Used By

[Explore 5 Standard card scripts referencing `Duel.RevealSelectDeckSequence`](/tools/script-explorer?format=standard&mode=code&q=Duel.RevealSelectDeckSequence).

::: details Browse 5 matching cards

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Hollowrokket Dragon | `51548207` | [Scripts/c51548207.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c51548207.lua) | 2 |
| Kewl Tune Cue | `16387555` | [Scripts/c16387555.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c16387555.lua) | 2 |
| Kashtira Ogre | `94392192` | [Scripts/c94392192.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c94392192.lua) | 2 |
| Puppet Shark | `53323475` | [Scripts/c53323475.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c53323475.lua) | 2 |
| Hatsugai | `43618262` | [Scripts/c43618262.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c43618262.lua) | 2 |

:::

## Script Examples

### Hollowrokket Dragon (`51548207`)

Source: [Scripts/c51548207.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c51548207.lua)

```lua
		local g=Duel.GetDecktopGroup(1-tp,ct)
		Duel.Hint(HINT_SELECTMSG,tp,HINTMSG_REMOVE)
		Duel.RevealSelectDeckSequence(true)
		local sg=g:FilterSelect(tp,Card.IsAbleToRemove,1,1,nil,tp)
		Duel.RevealSelectDeckSequence(false)
```

### Kewl Tune Cue (`16387555`)

Source: [Scripts/c16387555.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c16387555.lua)

```lua
	local g=Duel.GetDecktopGroup(1-tp,2)
	Duel.Hint(HINT_SELECTMSG,tp,HINTMSG_REMOVE)
	Duel.RevealSelectDeckSequence(true)
	local sg=g:FilterSelect(tp,Card.IsAbleToRemove,1,1,nil)
	Duel.RevealSelectDeckSequence(false)
```

### Kashtira Ogre (`94392192`)

Source: [Scripts/c94392192.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c94392192.lua)

```lua
	local g=Duel.GetDecktopGroup(1-tp,ct)
	Duel.Hint(HINT_SELECTMSG,tp,HINTMSG_REMOVE)
	Duel.RevealSelectDeckSequence(true)
	local sg=g:FilterSelect(tp,c94392192.rmfilter,1,1,nil,tp)
	Duel.RevealSelectDeckSequence(false)
```
