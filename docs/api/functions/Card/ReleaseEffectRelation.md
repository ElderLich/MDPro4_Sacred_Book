# Card.ReleaseEffectRelation

## Signature

```lua
Card.ReleaseEffectRelation(Card c, Effect e) -> void
```

## Description

Releases c's relation to effect e.

## Parameters

- `c` `Card`
- `e` `Effect`

## Source

- [`libcard.cpp:3618`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3618)
- [`Define/def.lua:1163`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L1163)

## Used By

[Explore 3 Standard card scripts referencing `Card.ReleaseEffectRelation`](/tools/script-explorer?format=standard&mode=code&q=Card.ReleaseEffectRelation).

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Chaos Magical Hats | `2372506` | [Scripts/c2372506.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c2372506.lua) | 1 |
| Bait Doll | `7165085` | [Scripts/c7165085.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c7165085.lua) | 2 |
| Double Spell | `24096228` | [Scripts/c24096228.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c24096228.lua) | 2 |

## Script Examples

### Chaos Magical Hats (`2372506`)

Source: [Scripts/c2372506.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c2372506.lua)

```lua
		Duel.ChangePosition(tc,POS_FACEDOWN_DEFENSE)
		local ce=Duel.GetChainInfo(ev,CHAININFO_TRIGGERING_EFFECT)
		tc:ReleaseEffectRelation(ce)
	end
	for sc in aux.Next(sg) do
```

### Bait Doll (`7165085`)

Source: [Scripts/c7165085.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c7165085.lua)

```lua
				end
				if operation then operation(te,tep,eg,ep,ev,re,r,rp) end
				tc:ReleaseEffectRelation(te)
				tg=g:GetFirst()
				while tg do
```

### Double Spell (`24096228`)

Source: [Scripts/c24096228.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c24096228.lua)

```lua
		end
	end
	tc:ReleaseEffectRelation(te)
	etc=g:GetFirst()
	while etc do
```
