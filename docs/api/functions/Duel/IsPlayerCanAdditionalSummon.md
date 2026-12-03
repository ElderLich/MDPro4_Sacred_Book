# Duel.IsPlayerCanAdditionalSummon

## Signature

```lua
Duel.IsPlayerCanAdditionalSummon(int player) -> bool
```

## Description

Returns true when player has no pending extra Normal Summon marker in core.extra_summon.

## Parameters

- `player` `int`

## Returns

- `bool`

## Source

- [`libduel.cpp:5063`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L5063)
- [`Define/def.lua:3454`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L3454)

## Used By

[Explore 23 Standard card scripts referencing `Duel.IsPlayerCanAdditionalSummon`](/tools/script-explorer?format=standard&mode=code&q=Duel.IsPlayerCanAdditionalSummon).

::: details Browse 23 matching cards

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Synchro Fellowship | `43834302` | [Scripts/c43834302.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c43834302.lua) | 2 |
| Red-Eyes Retro Dragon | `53485634` | [Scripts/c53485634.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c53485634.lua) | 1 |
| Gimmick Puppet Fantasix Machinix | `76290637` | [Scripts/c76290637.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c76290637.lua) | 2 |
| Darkness Resonator | `83445539` | [Scripts/c83445539.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c83445539.lua) | 1 |
| Swap Frog | `9126351` | [Scripts/c9126351.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c9126351.lua) | 1 |
| Royal Archfiend | `58769832` | [Scripts/c58769832.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c58769832.lua) | 2 |
| Battlewasp - Sachi the Ceremonial Bow | `71456737` | [Scripts/c71456737.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c71456737.lua) | 1 |
| Shadow's Light | `61322713` | [Scripts/c61322713.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c61322713.lua) | 1 |
| Ancient Chant | `78665705` | [Scripts/c78665705.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c78665705.lua) | 2 |
| Scrap Raptor | `80529459` | [Scripts/c80529459.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c80529459.lua) | 2 |
| Maginificent Magikey Mafteal | `15983048` | [Scripts/c15983048.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c15983048.lua) | 1 |
| Knightmare Goblin | `39064822` | [Scripts/c39064822.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c39064822.lua) | 1 |
| U.A. Hyper Stadium | `12931061` | [Scripts/c12931061.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c12931061.lua) | 1 |
| Yosenju Kodam | `23740893` | [Scripts/c23740893.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c23740893.lua) | 1 |
| Cartorhyn the Hidden Gem of the Seafront | `94076521` | [Scripts/c94076521.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c94076521.lua) | 1 |
| Balancer Lord | `8567955` | [Scripts/c8567955.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c8567955.lua) | 1 |
| Mithra the Thunder Vassal | `22404675` | [Scripts/c22404675.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c22404675.lua) | 1 |
| Noble Knight Custennin | `42472002` | [Scripts/c42472002.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c42472002.lua) | 1 |
| Simorgh, Bird of Beginning | `50820852` | [Scripts/c50820852.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c50820852.lua) | 1 |
| Vampire's Domain | `5795882` | [Scripts/c5795882.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c5795882.lua) | 1 |
| World Legacy - "World Key" | `40441990` | [Scripts/c40441990.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c40441990.lua) | 1 |
| Ice Knight | `99328137` | [Scripts/c99328137.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c99328137.lua) | 1 |
| Card Advance | `52112003` | [Scripts/c52112003.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c52112003.lua) | 1 |

:::

## Script Examples

### Synchro Fellowship (`43834302`)

Source: [Scripts/c43834302.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c43834302.lua)

```lua
	if chkc then return chkc:IsLocation(LOCATION_MZONE) and s.lvfilter(chkc) end
	if chk==0 then return Duel.IsExistingTarget(s.lvfilter,tp,LOCATION_MZONE,0,1,nil) and Duel.GetFlagEffect(tp,id)==0
		and Duel.IsPlayerCanSummon(tp) and Duel.IsPlayerCanAdditionalSummon(tp)
	end
	Duel.Hint(HINT_SELECTMSG,tp,HINTMSG_TARGET)
```

### Red-Eyes Retro Dragon (`53485634`)

Source: [Scripts/c53485634.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c53485634.lua)

```lua
end
function c53485634.sumtg(e,tp,eg,ep,ev,re,r,rp,chk)
	if chk==0 then return Duel.IsPlayerCanSummon(tp) and Duel.IsPlayerCanAdditionalSummon(tp) end
end
function c53485634.sumop(e,tp,eg,ep,ev,re,r,rp)
```

### Gimmick Puppet Fantasix Machinix (`76290637`)

Source: [Scripts/c76290637.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c76290637.lua)

```lua
function s.thtg(e,tp,eg,ep,ev,re,r,rp,chk)
	if chk==0 then return Duel.IsExistingMatchingCard(s.thfilter,tp,LOCATION_DECK,0,1,nil)
		and Duel.IsPlayerCanSummon(tp) and Duel.IsPlayerCanAdditionalSummon(tp) end
	Duel.Hint(HINT_OPSELECTED,1-tp,e:GetDescription())
	Duel.SetOperationInfo(0,CATEGORY_TOHAND,nil,1,tp,LOCATION_DECK)
```
