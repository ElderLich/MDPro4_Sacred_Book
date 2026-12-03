# Auxiliary.GetFieldIndex

## Signature

```lua
Auxiliary.GetFieldIndex(Card c) -> int,int
```

## Description

Returns c's global row and column indexes from player 0's field viewpoint.

## Parameters

- `c` `Card`

## Returns

- `int`
- `int`

## Source

- [`Utilities/utility.lua:673`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Utilities/utility.lua#L673)

## Used By

[Explore 1 Standard card script referencing `Auxiliary.GetFieldIndex`](/tools/script-explorer?format=standard&mode=code&q=Auxiliary.GetFieldIndex).

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Gold Pride - Nytro Blaster | `58884063` | [Scripts/c58884063.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c58884063.lua) | 1 |

## Script Examples

### Gold Pride - Nytro Blaster (`58884063`)

Source: [Scripts/c58884063.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c58884063.lua)

```lua
	local tc=Duel.GetFirstTarget()
	if tc:IsRelateToEffect(e) and tc:IsType(TYPE_MONSTER) then
		local row,column=aux.GetFieldIndex(tc)
		if Duel.Destroy(tc,REASON_EFFECT)==0 or row<0 or column<0 then
			return
```
