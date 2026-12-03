# Duel.SetCoinResult

## Signature

```lua
Duel.SetCoinResult(int res, ... any) -> void
```

## Description

Sets the stored coin results in the core result slots; only 0 and 1 are preserved, and other values are stored as 0.

## Parameters

- `res` `int`
- `...` `any`

## Source

- [`libduel.cpp:5045`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L5045)
- [`Define/def.lua:3323`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L3323)

## Used By

[Explore 1 Standard card script referencing `Duel.SetCoinResult`](/tools/script-explorer?format=standard&mode=code&q=Duel.SetCoinResult).

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Proton Blast | `49511705` | [Scripts/c49511705.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c49511705.lua) | 1 |

## Script Examples

### Proton Blast (`49511705`)

Source: [Scripts/c49511705.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c49511705.lua)

```lua
		res[i]=1
	end
	Duel.SetCoinResult(table.unpack(res))
end
```
