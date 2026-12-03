# Card.IsLinkMarker

## Signature

```lua
Card.IsLinkMarker(Card c, int dir) -> bool
```

## Description

Checks whether c has Link Marker direction dir.

## Parameters

- `c` `Card`
- `dir` `int`

## Returns

- `bool`

## Source

- [`libcard.cpp:3472`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3472)
- [`Define/def.lua:272`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L272)

## Used By

[Explore 3 Standard card scripts referencing `Card.IsLinkMarker`](/tools/script-explorer?format=standard&mode=code&q=Card.IsLinkMarker).

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Cynet Circuit | `82886276` | [Scripts/c82886276.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c82886276.lua) | 8 |
| Firewall eXceed Dragon | `21065189` | [Scripts/c21065189.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c21065189.lua) | 8 |
| Knightmare Corruptor Iblee | `10158145` | [Scripts/c10158145.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c10158145.lua) | 2 |

## Script Examples

### Cynet Circuit (`82886276`)

Source: [Scripts/c82886276.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c82886276.lua)

```lua
function s.get_zone(c,seq)
	local zone=0
	if seq<4 and c:IsLinkMarker(LINK_MARKER_LEFT) then zone=bit.replace(zone,0x1,seq+1) end
	if seq>0 and seq<5 and c:IsLinkMarker(LINK_MARKER_RIGHT) then zone=bit.replace(zone,0x1,seq-1) end
	if seq==5 and c:IsLinkMarker(LINK_MARKER_TOP_LEFT) then zone=bit.replace(zone,0x1,2) end
```

### Firewall eXceed Dragon (`21065189`)

Source: [Scripts/c21065189.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c21065189.lua)

```lua
function c21065189.get_zone(c,seq)
	local zone=0
	if seq<4 and c:IsLinkMarker(LINK_MARKER_LEFT) then zone=bit.replace(zone,0x1,seq+1) end
	if seq>0 and seq<5 and c:IsLinkMarker(LINK_MARKER_RIGHT) then zone=bit.replace(zone,0x1,seq-1) end
	if seq==5 and c:IsLinkMarker(LINK_MARKER_TOP_LEFT) then zone=bit.replace(zone,0x1,2) end
```

### Knightmare Corruptor Iblee (`10158145`)

Source: [Scripts/c10158145.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c10158145.lua)

```lua
function c10158145.get_zone(c,seq)
	local zone=0
	if seq<4 and c:IsLinkMarker(LINK_MARKER_LEFT) then zone=bit.replace(zone,0x1,seq+1) end
	if seq>0 and seq<5 and c:IsLinkMarker(LINK_MARKER_RIGHT) then zone=bit.replace(zone,0x1,seq-1) end
	return zone
```
