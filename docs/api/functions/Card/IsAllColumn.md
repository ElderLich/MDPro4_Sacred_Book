# Card.IsAllColumn

## Signature

```lua
Card.IsAllColumn(Card c) -> bool
```

## Description

Checks whether c is treated as occupying or applying to all columns.

## Parameters

- `c` `Card`

## Returns

- `bool`

## Source

- [`libcard.cpp:3484`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3484)
- [`Define/def.lua:344`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L344)

## Used By

[Explore 1 Standard card script referencing `Card.IsAllColumn`](/tools/script-explorer?format=standard&mode=code&q=Card.IsAllColumn).

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Bingo! | `99505609` | [Scripts/c99505609.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c99505609.lua) | 1 |

## Script Examples

### Bingo! (`99505609`)

Source: [Scripts/c99505609.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c99505609.lua)

```lua
		return c:GetColumnGroupCount()==4
	end
	return c:IsAllColumn()
end
function s.zonefilter(c)
```
