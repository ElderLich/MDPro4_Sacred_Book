# Auxiliary.xyzlimit

## Signature

```lua
Auxiliary.xyzlimit(Effect e, Effect se, any sp, any st) -> void
```

## Description

Special Summon condition helper that returns true only when st contains SUMMON_TYPE_XYZ.

## Parameters

- `e` `Effect`
- `se` `Effect`
- `sp` `any`
- `st` `any`

## Source

- [`Utilities/procedure.lua:2354`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Utilities/procedure.lua#L2354)

## Used By

[Explore 1 Standard card script referencing `Auxiliary.xyzlimit`](/tools/script-explorer?format=standard&mode=code&q=Auxiliary.xyzlimit).

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Number 22: Zombiestein | `73445448` | [Scripts/c73445448.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c73445448.lua) | 1 |

## Script Examples

### Number 22: Zombiestein (`73445448`)

Source: [Scripts/c73445448.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c73445448.lua)

```lua
	e1:SetType(EFFECT_TYPE_SINGLE)
	e1:SetCode(EFFECT_SPSUMMON_CONDITION)
	e1:SetValue(aux.xyzlimit)
	c:RegisterEffect(e1)
	--negate
```
