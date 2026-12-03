# Duel.MajesticCopy

## Signature

```lua
Duel.MajesticCopy(Card c1, Card c2) -> void
```

## Description

Copies monster initial effects from copy_target onto c until the End Phase.
It copies chain-link monster effects, skips Xyz Material effects, converts mandatory trigger/quick effects to optional versions, and does not copy Spell/Trap effects.

## Parameters

- `c1` `Card`
- `c2` `Card`

## Source

- [`libduel.cpp:5077`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L5077)
- [`Define/def.lua:3528`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L3528)

## Used By

[Explore 1 Standard card script referencing `Duel.MajesticCopy`](/tools/script-explorer?format=standard&mode=code&q=Duel.MajesticCopy).

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Majestic Star Dragon | `7841112` | [Scripts/c7841112.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c7841112.lua) | 1 |

## Script Examples

### Majestic Star Dragon (`7841112`)

Source: [Scripts/c7841112.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c7841112.lua)

```lua
		e2:SetReset(RESET_EVENT+RESETS_STANDARD+RESET_PHASE+PHASE_END)
		tc:RegisterEffect(e2)
		Duel.MajesticCopy(c,tc)
	end
end
```
