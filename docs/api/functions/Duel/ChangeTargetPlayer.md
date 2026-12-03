# Duel.ChangeTargetPlayer

## Signature

```lua
Duel.ChangeTargetPlayer(int chainc, int player) -> void
```

## Description

Changes the target player recorded for Chain Link count.

## Parameters

- `chainc` `int`
- `player` `int`

## Source

- [`libduel.cpp:4929`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L4929)
- [`Define/def.lua:2446`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L2446)

## Guided Examples

Learn how to use this function in context:

- [Player-Targeted Effects](/learn/player-targeted-effects)

## Used By

[Explore 1 Standard card script referencing `Duel.ChangeTargetPlayer`](/tools/script-explorer?format=standard&mode=code&q=Duel.ChangeTargetPlayer).

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Mystical Refpanel | `35563539` | [Scripts/c35563539.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c35563539.lua) | 1 |

## Script Examples

### Mystical Refpanel (`35563539`)

Source: [Scripts/c35563539.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c35563539.lua)

```lua
function c35563539.activate(e,tp,eg,ep,ev,re,r,rp)
	local p=Duel.GetChainInfo(ev,CHAININFO_TARGET_PLAYER)
	Duel.ChangeTargetPlayer(ev,1-p)
end
```
