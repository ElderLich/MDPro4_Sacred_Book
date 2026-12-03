# Duel.ShuffleSetCard

## Signature

```lua
Duel.ShuffleSetCard(Group g) -> void
```

## Description

Randomly reorders the Set cards in g, used for effects such as Magical Hats.

## Parameters

- `g` `Group`

## Source

- [`libduel.cpp:4922`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L4922)
- [`Define/def.lua:2407`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L2407)

## Used By

[Explore 5 Standard card scripts referencing `Duel.ShuffleSetCard`](/tools/script-explorer?format=standard&mode=code&q=Duel.ShuffleSetCard).

::: details Browse 5 matching cards

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Chaos Magical Hats | `2372506` | [Scripts/c2372506.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c2372506.lua) | 1 |
| Magical Hats | `81210420` | [Scripts/c81210420.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c81210420.lua) | 1 |
| Morphing Jar #2 | `79106360` | [Scripts/c79106360.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c79106360.lua) | 2 |
| Wandering Mummy | `42994702` | [Scripts/c42994702.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c42994702.lua) | 1 |
| Shifting Shadows | `59237154` | [Scripts/c59237154.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c59237154.lua) | 1 |

:::

## Script Examples

### Chaos Magical Hats (`2372506`)

Source: [Scripts/c2372506.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c2372506.lua)

```lua
	Duel.ConfirmCards(1-tp,sg)
	sg:AddCard(tc)
	Duel.ShuffleSetCard(sg)
	local tg=Group.CreateGroup()
	Duel.ChangeTargetCard(ev,tg)
```

### Magical Hats (`81210420`)

Source: [Scripts/c81210420.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c81210420.lua)

```lua
	Duel.ConfirmCards(1-tp,sg)
	sg:AddCard(tc)
	Duel.ShuffleSetCard(sg)
	sg:RemoveCard(tc)
	sg:KeepAlive()
```

### Morphing Jar #2 (`79106360`)

Source: [Scripts/c79106360.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c79106360.lua)

```lua
	if ct2>0 then g2=c79106360.sp(e,1-tp,ct2) end
	Duel.SpecialSummonComplete()
	if g1 then Duel.ShuffleSetCard(g1) end
	if g2 then Duel.ShuffleSetCard(g2) end
end
```
