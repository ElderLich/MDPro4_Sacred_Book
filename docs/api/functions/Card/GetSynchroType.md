# Card.GetSynchroType

## Signature

```lua
Card.GetSynchroType(Card c) -> int
```

## Description

Returns c's Synchro Material Type mask used by Synchro Material checks.

## Parameters

- `c` `Card`

## Returns

- `int`

## Source

- [`libcard.cpp:3456`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3456)
- [`Define/def.lua:185`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L185)

## Used By

[Explore 1 Standard card script referencing `Card.GetSynchroType`](/tools/script-explorer?format=standard&mode=code&q=Card.GetSynchroType).

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Metaphys Horus | `36898537` | [Scripts/c36898537.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c36898537.lua) | 1 |

## Script Examples

### Metaphys Horus (`36898537`)

Source: [Scripts/c36898537.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c36898537.lua)

```lua
	while tc do
		if not tc:IsSynchroType(TYPE_TUNER) then
			tpe=bit.bor(tpe,tc:GetSynchroType())
		end
		tc=g:GetNext()
```
