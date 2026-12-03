# Duel.MoveToField

## Signature

```lua
Duel.MoveToField(Card c, int move_player, int target_player, int dest, int positions, bool enable, [int zone]) -> bool
```

## Description

Moves c onto target_player's field and returns true if the move succeeds.
dest is normally LOCATION_MZONE or LOCATION_SZONE. LOCATION_FZONE and LOCATION_PZONE are accepted and converted to the matching Spell & Trap Zone handling by the core.
For LOCATION_PZONE, the core requires a Pendulum Card, lets the player choose an open Pendulum Zone, and sends the card to the GY by rule if no matching Pendulum Zone is usable.
Use this for field placement, not for Equip relationships; Equip Cards should use Duel.Equip.

## How To Use It

Use this for effects that place an existing card directly onto the field, such as moving a card to the Field Zone, Pendulum Zone, or Spell & Trap Zone.

```lua
if tc:IsRelateToEffect(e) then
    Duel.MoveToField(tc,tp,tp,LOCATION_SZONE,POS_FACEUP,true)
end
```

`enable=true` applies the moved card's field effects immediately. The optional `zone` mask restricts which zone can be used.

## Related Functions

- [Duel.GetLocationCount](/api/functions/Duel/GetLocationCount)
- [Duel.GetSZoneCount](/api/functions/Duel/GetSZoneCount)
- [Duel.ReturnToField](/api/functions/Duel/ReturnToField)

## Parameters

- `c` `Card` - Card to move.
- `move_player` `int` - Player making the placement selection.
- `target_player` `int` - Player whose field receives the card.
- `dest` `int` - Destination location. LOCATION_PZONE is accepted for Pendulum Zone placement.
- `positions` `int` - Allowed position mask, commonly POS_FACEUP for Pendulum Zone placement.
- `enable` `bool` - Whether to enable the card's field effects after it moves. Local Pendulum placement scripts commonly pass true.
- `zone` `int` optional - Optional zone mask. For LOCATION_PZONE, low bit 0 allows the left Pendulum Zone and low bit 1 allows the right Pendulum Zone; omitted defaults to both.

## Returns

- `bool` - true if the move succeeds; false if the move is invalid or no usable zone is available.

## Source

- [`libduel.cpp:4886`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L4886)
- [`Define/def.lua:2162`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L2162)

## Guided Examples

Learn how to use this function in context:

- [Counters](/learn/counters)
- [Equip Spells and Equip Cards](/learn/equip-spells)
- [Field Spells](/learn/field-spells)
- [Functions That Move Cards Across Locations](/learn/moving-cards)
- [Pendulum Procedure Guide](/learn/pendulum-procedure)

## Used By

[Explore 279 Standard card scripts referencing `Duel.MoveToField`](/tools/script-explorer?format=standard&mode=code&q=Duel.MoveToField).

::: details Browse 24 matching cards

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| [Astrograph Sorcerer, the Starfrost Magician](/examples/cards/48171151) | `48171151` | [Scripts/c48171151.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c48171151.lua) | 1 |
| [Omega Vidolium the Power Patron of Heaven's End](/examples/cards/90917401) | `90917401` | [Scripts/c90917401.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c90917401.lua) | 1 |
| [Astrograph Sorcerer](/examples/cards/76794549) | `76794549` | [Scripts/c76794549.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c76794549.lua) | 1 |
| [D/D/D Alfred the Divine Sage King](/examples/cards/11852093) | `11852093` | [Scripts/c11852093.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c11852093.lua) | 1 |
| [Ursarctic Polari](/examples/cards/27693363) | `27693363` | [Scripts/c27693363.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c27693363.lua) | 1 |
| [D/D/D/D Dimensional King Arc Crisis](/examples/cards/71398055) | `71398055` | [Scripts/c71398055.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c71398055.lua) | 1 |
| [Ghostrick Renovation](/examples/cards/61818176) | `61818176` | [Scripts/c61818176.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c61818176.lua) | 1 |
| [Odd-Eyes Arcray Dragon](/examples/cards/6218704) | `6218704` | [Scripts/c6218704.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c6218704.lua) | 2 |
| [Yummy★Snatchy](/examples/cards/30581601) | `30581601` | [Scripts/c30581601.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c30581601.lua) | 1 |
| [Chef de Nouvelles](/examples/cards/29251488) | `29251488` | [Scripts/c29251488.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c29251488.lua) | 1 |
| [Chronograph Sorcerer](/examples/cards/12289247) | `12289247` | [Scripts/c12289247.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c12289247.lua) | 1 |
| [Radiant Typhoon Varuroon, the Marine Eidolon](/examples/cards/39341885) | `39341885` | [Scripts/c39341885.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c39341885.lua) | 2 |
| [Camelot, Realm of Noble Knights and Noble Arms](/examples/cards/15635751) | `15635751` | [Scripts/c15635751.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c15635751.lua) | 2 |
| [D/D/D/D Super-Dimensional Sovereign Emperor Zero Paradox](/examples/cards/97417863) | `97417863` | [Scripts/c97417863.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c97417863.lua) | 2 |
| [Starving Venemy Dragon](/examples/cards/93729065) | `93729065` | [Scripts/c93729065.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c93729065.lua) | 1 |
| Aroma Blend | `25861589` | [Scripts/c25861589.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c25861589.lua) | 1 |
| Starving Venom Wing Dragon | `5148778` | [Scripts/c5148778.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c5148778.lua) | 1 |
| Plunder Patrollship Jord | `85969517` | [Scripts/c85969517.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c85969517.lua) | 1 |
| Sea Stealth Attack | `19089195` | [Scripts/c19089195.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c19089195.lua) | 2 |
| D/D/D Deviser King Deus Machinex | `46593546` | [Scripts/c46593546.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c46593546.lua) | 2 |
| Yummy☆Surprise | `29369059` | [Scripts/c29369059.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c29369059.lua) | 1 |
| Odd-Eyes Rebellion Dragon Overlord | `98452268` | [Scripts/c98452268.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c98452268.lua) | 1 |
| Nirvana High Paladin | `80896940` | [Scripts/c80896940.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c80896940.lua) | 1 |
| Angelechy Opposition | `86457955` | [Scripts/c86457955.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c86457955.lua) | 1 |

:::

## Script Examples

### Astrograph Sorcerer, the Starfrost Magician (`48171151`)

Source: [Scripts/c48171151.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c48171151.lua)

```lua
	local g=Duel.SelectMatchingCard(tp,s.pfilter,tp,LOCATION_HAND+LOCATION_DECK,0,1,1,nil,tp)
	local tc=g:GetFirst()
	if tc and Duel.MoveToField(tc,tp,tp,LOCATION_PZONE,POS_FACEUP,true) then
		local e1=Effect.CreateEffect(c)
		e1:SetType(EFFECT_TYPE_SINGLE)
```

### Omega Vidolium the Power Patron of Heaven's End (`90917401`)

Source: [Scripts/c90917401.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c90917401.lua)

```lua
	local c=e:GetHandler()
	if c:IsRelateToChain() and c:IsLocation(LOCATION_MZONE) then
		Duel.MoveToField(c,tp,tp,LOCATION_PZONE,POS_FACEUP,true)
	end
end
```

### Astrograph Sorcerer (`76794549`)

Source: [Scripts/c76794549.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c76794549.lua)

```lua
		end
		if op==0 then
			Duel.MoveToField(tc,tp,tp,LOCATION_PZONE,POS_FACEUP,true)
		else
			Duel.SpecialSummon(tc,0,tp,tp,false,false,POS_FACEUP)
```
