# Auxiliary.GetCappedXyzLevel

## Signature

```lua
Auxiliary.GetCappedXyzLevel(Card c) -> void
```

## Description

Returns c's current Level, capped at MAX_XYZ_LEVEL.

## Parameters

- `c` `Card`

## Source

- [`Utilities/utility.lua:1531`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Utilities/utility.lua#L1531)

## Used By

[Explore 1 Standard card script referencing `Auxiliary.GetCappedXyzLevel`](/tools/script-explorer?format=standard&mode=code&q=Auxiliary.GetCappedXyzLevel).

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Satellarknight Capella | `86466163` | [Scripts/c86466163.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c86466163.lua) | 1 |

## Script Examples

### Satellarknight Capella (`86466163`)

Source: [Scripts/c86466163.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c86466163.lua)

```lua
end
function c86466163.xyzlv(e,c,rc)
	return 0x30050000|aux.GetCappedXyzLevel(c)
end
```
