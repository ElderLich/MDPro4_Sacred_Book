# Duel.IsAbleToEnterBP

## Signature

```lua
Duel.IsAbleToEnterBP() -> bool
```

## Description

Checks whether the current turn player can still enter the Battle Phase.
The core requires the duel to allow first-turn attacks or not be turn 1, the current phase to be before PHASE_BATTLE_START, and the turn player not to be affected by EFFECT_CANNOT_BP.

## Returns

- `bool`

## Source

- [`libduel.cpp:5075`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L5075)
- [`Define/def.lua:3518`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L3518)

## Used By

[Explore 75 Standard card scripts referencing `Duel.IsAbleToEnterBP`](/tools/script-explorer?format=standard&mode=code&q=Duel.IsAbleToEnterBP).

::: details Browse 24 matching cards

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| [Pendulum Evolution](/examples/cards/55795155) | `55795155` | [Scripts/c55795155.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c55795155.lua) | 1 |
| Performage Trapeze Magician | `17016362` | [Scripts/c17016362.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c17016362.lua) | 1 |
| Vernusylph of the Thawing Mountains | `9238125` | [Scripts/c9238125.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c9238125.lua) | 1 |
| Joyous Melffys | `53054164` | [Scripts/c53054164.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c53054164.lua) | 1 |
| H.E.R.O. Flash! | `18482473` | [Scripts/c18482473.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c18482473.lua) | 2 |
| Mega Fortress Whale | `96546575` | [Scripts/c96546575.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c96546575.lua) | 1 |
| Update Jammer | `88093706` | [Scripts/c88093706.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c88093706.lua) | 1 |
| D/D Defense Soldier | `93317313` | [Scripts/c93317313.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c93317313.lua) | 1 |
| Ukiyoe-P.U.N.K. Rising Carp | `18313046` | [Scripts/c18313046.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c18313046.lua) | 1 |
| Shooting Star Dragon | `24696097` | [Scripts/c24696097.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c24696097.lua) | 1 |
| Eclipse Twins | `45852939` | [Scripts/c45852939.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c45852939.lua) | 1 |
| Heavy Armored Train Ironwolf | `49121795` | [Scripts/c49121795.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c49121795.lua) | 1 |
| Heroic Champion - Claivesolish | `97453744` | [Scripts/c97453744.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c97453744.lua) | 1 |
| Diplexer Chimera | `78084378` | [Scripts/c78084378.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c78084378.lua) | 1 |
| Raidraptor - Revolution Falcon | `81927732` | [Scripts/c81927732.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c81927732.lua) | 1 |
| Double Iris Magician | `49684352` | [Scripts/c49684352.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c49684352.lua) | 1 |
| Duralume, Vaalmonican Heathen Hallow | `76821171` | [Scripts/c76821171.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c76821171.lua) | 1 |
| Sunavalon Melias | `44478599` | [Scripts/c44478599.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c44478599.lua) | 1 |
| Performage Fire Dancer | `7934362` | [Scripts/c7934362.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c7934362.lua) | 1 |
| Inzektor Hopper | `52601736` | [Scripts/c52601736.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c52601736.lua) | 1 |
| Number 47: Nightmare Shark | `31320433` | [Scripts/c31320433.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c31320433.lua) | 1 |
| SPYRAL GEAR - Last Resort | `37433748` | [Scripts/c37433748.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c37433748.lua) | 1 |
| Go! - D/D/D Divine Zero King Rage | `40227329` | [Scripts/c40227329.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c40227329.lua) | 2 |
| Noble Arms - Clarent | `41359411` | [Scripts/c41359411.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c41359411.lua) | 1 |

:::

## Script Examples

### Pendulum Evolution (`55795155`)

Source: [Scripts/c55795155.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c55795155.lua)

```lua
end
function c55795155.atkcon(e,tp,eg,ep,ev,re,r,rp)
	return Duel.IsAbleToEnterBP()
end
function c55795155.atkfilter(c)
```

### Performage Trapeze Magician (`17016362`)

Source: [Scripts/c17016362.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c17016362.lua)

```lua
end
function c17016362.mtcon(e,tp,eg,ep,ev,re,r,rp)
	return Duel.GetCurrentPhase()==PHASE_MAIN1 and Duel.IsAbleToEnterBP()
end
function c17016362.mtcost(e,tp,eg,ep,ev,re,r,rp,chk)
```

### Vernusylph of the Thawing Mountains (`9238125`)

Source: [Scripts/c9238125.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c9238125.lua)

```lua
end
function c9238125.atkcon(e,tp,eg,ep,ev,re,r,rp)
	return Duel.IsAbleToEnterBP()
end
function c9238125.atkfilter(c)
```
