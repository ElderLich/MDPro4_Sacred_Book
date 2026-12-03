# Group.Equal

## Signature

```lua
Group.Equal(Group g1, Group g2) -> bool
```

## Description

Checks whether g1 and g2 contain exactly the same cards in the same internal order.

## Parameters

- `g1` `Group`
- `g2` `Group`

## Returns

- `bool`

## Source

- [`libgroup.cpp:936`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libgroup.cpp#L936)
- [`Define/def.lua:4092`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L4092)

## Used By

[Explore 1 Standard card script referencing `Group.Equal`](/tools/script-explorer?format=standard&mode=code&q=Group.Equal).

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Pole Position | `73578229` | [Scripts/c73578229.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c73578229.lua) | 1 |

## Script Examples

### Pole Position (`73578229`)

Source: [Scripts/c73578229.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c73578229.lua)

```lua
	if g:GetCount()>0 then
		local ag=g:GetMaxGroup(Card.GetAttack)
		if ag:Equal(preg) then return end
		preg:Clear()
		preg:Merge(ag)
```
