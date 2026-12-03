# Card.GetPreviousTypeOnField

## Signature

```lua
Card.GetPreviousTypeOnField(Card c) -> int
```

## Description

Returns the Type value recorded for c's previous on-field state.

## Parameters

- `c` `Card`

## Returns

- `int`

## Source

- [`libcard.cpp:3502`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3502)
- [`Define/def.lua:439`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L439)

## Used By

[Explore 77 Standard card scripts referencing `Card.GetPreviousTypeOnField`](/tools/script-explorer?format=standard&mode=code&q=Card.GetPreviousTypeOnField).

::: details Browse 24 matching cards

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Amazoness Swordmaster | `90139089` | [Scripts/c90139089.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c90139089.lua) | 1 |
| Fossil Fusion | `59419719` | [Scripts/c59419719.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c59419719.lua) | 1 |
| Supreme King Dragon Lightwurm | `41908872` | [Scripts/c41908872.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c41908872.lua) | 1 |
| Performapal Celestial Magician | `58092907` | [Scripts/c58092907.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c58092907.lua) | 1 |
| Ursarctic Quint Charge | `15758127` | [Scripts/c15758127.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c15758127.lua) | 1 |
| Anubis the Last Judge | `60411677` | [Scripts/c60411677.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c60411677.lua) | 1 |
| Chevreuil, Hunting Scout of the Deep Forest | `13023431` | [Scripts/c13023431.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c13023431.lua) | 1 |
| Despia, Theater of the Branded | `99543666` | [Scripts/c99543666.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c99543666.lua) | 1 |
| World Legacy Collapse | `36197902` | [Scripts/c36197902.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c36197902.lua) | 1 |
| Pendulum Witch | `43502497` | [Scripts/c43502497.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c43502497.lua) | 1 |
| Gray Layer | `18616294` | [Scripts/c18616294.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c18616294.lua) | 1 |
| Odd-Eyes Lancer Dragon | `83347294` | [Scripts/c83347294.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c83347294.lua) | 1 |
| Peaceful Planet Calarium | `82460246` | [Scripts/c82460246.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c82460246.lua) | 1 |
| Evil HERO Inferno Wing - Backfire | `59893882` | [Scripts/c59893882.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c59893882.lua) | 1 |
| Grenosaurus Giga-Cannon | `34481518` | [Scripts/c34481518.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c34481518.lua) | 1 |
| Salamangreat Zebroid X | `44161893` | [Scripts/c44161893.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c44161893.lua) | 1 |
| Synchro Overtop | `653675` | [Scripts/c653675.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c653675.lua) | 1 |
| Gussari @Ignister | `55762976` | [Scripts/c55762976.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c55762976.lua) | 1 |
| Tenyi Spirit - Shthana | `24557335` | [Scripts/c24557335.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c24557335.lua) | 1 |
| Valiant Shark Lancer | `23672629` | [Scripts/c23672629.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c23672629.lua) | 1 |
| Sunvine Thrasher | `91557476` | [Scripts/c91557476.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c91557476.lua) | 1 |
| World Legacy - "World Ark" | `42388271` | [Scripts/c42388271.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c42388271.lua) | 1 |
| The Abyss Dragon Swordsoul | `5141117` | [Scripts/c5141117.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c5141117.lua) | 1 |
| Aluber the Jester of Despia | `62962630` | [Scripts/c62962630.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c62962630.lua) | 1 |

:::

## Script Examples

### Amazoness Swordmaster (`90139089`)

Source: [Scripts/c90139089.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c90139089.lua)

```lua
	else
		return bc:GetPreviousPosition()&POS_FACEUP>0 and bc:GetPreviousLocation()&LOCATION_MZONE==LOCATION_MZONE and bc:IsPreviousControler(tp)
			and bc:GetPreviousTypeOnField()&TYPE_MONSTER==TYPE_MONSTER and bc:IsPreviousSetCard(0x4)
	end
end
```

### Fossil Fusion (`59419719`)

Source: [Scripts/c59419719.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c59419719.lua)

```lua
end
function c59419719.cfilter(c,tp)
	return c:IsPreviousSetCard(0x149) and c:GetPreviousTypeOnField()&TYPE_FUSION~=0
		and c:IsReason(REASON_BATTLE+REASON_EFFECT) and c:IsPreviousControler(tp) and c:IsPreviousLocation(LOCATION_MZONE)
end
```

### Supreme King Dragon Lightwurm (`41908872`)

Source: [Scripts/c41908872.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c41908872.lua)

```lua
end
function c41908872.thfilter2(c,tp)
	return c:IsReason(REASON_BATTLE+REASON_EFFECT) and bit.band(c:GetPreviousTypeOnField(),TYPE_PENDULUM)~=0
		and c:IsPreviousLocation(LOCATION_MZONE) and c:IsPreviousControler(tp) and c:IsPreviousPosition(POS_FACEUP)
end
```
