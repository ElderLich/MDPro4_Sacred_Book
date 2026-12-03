# Duel.NegateRelatedChain

## Signature

```lua
Duel.NegateRelatedChain(Card c, int reset_flag) -> void
```

## Description

For each current Chain Link whose triggering effect is handled by c and still related to c, registers a temporary EFFECT_DISABLE_CHAIN effect on c.
The generated disable effect resets with RESET_CHAIN, RESET_EVENT, and the supplied reset flags. The core does nothing if there is no earlier Chain Link to disable or if c is unaffected by the resolving effect.

## Parameters

- `c` `Card` - Card whose related earlier Chain Links should receive EFFECT_DISABLE_CHAIN.
- `reset_flag` `int` - Additional reset mask ORed with RESET_CHAIN and RESET_EVENT on each generated disable effect.

## Source

- `D:\Programs\GitHub\ygopro-core\libduel.cpp:4935`

## Guided Examples

Learn how to use this function in context:

- [Negation And Immunity](/learn/negation-and-immunity)
- [Reset Flags And Effect Duration](/learn/reset-flags-and-duration)

## Used By

Generated from the local `Scripts/` folder and `cards.cdb`.

- Detected in **230** indexed script(s).
- Search this function in the [Script Explorer](/tools/script-explorer?format=standard&mode=code&q=Duel.NegateRelatedChain) with `Duel.NegateRelatedChain`.

| Card | ID | Script | Detected Calls |
| --- | ---: | --- | ---: |
| [El Shaddoll Apkallone](/examples/cards/50907446) | `50907446` | [Scripts/c50907446.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c50907446.lua) | 1 |
| [Splendor of the Winter Raven Witch](/examples/cards/5837376) | `5837376` | [Scripts/c5837376.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c5837376.lua) | 1 |
| [D/D/D/D Dimensional King Arc Crisis](/examples/cards/71398055) | `71398055` | [Scripts/c71398055.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c71398055.lua) | 1 |
| [Shooting Majestic Star Dragon](/examples/cards/40939228) | `40939228` | [Scripts/c40939228.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c40939228.lua) | 1 |
| [Starving Venemy Dragon](/examples/cards/93729065) | `93729065` | [Scripts/c93729065.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c93729065.lua) | 1 |
| [DoSolfachord Coolia](/examples/cards/80776622) | `80776622` | [Scripts/c80776622.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c80776622.lua) | 1 |
| [Transonic Bird](/examples/cards/34072799) | `34072799` | [Scripts/c34072799.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c34072799.lua) | 1 |
| Starving Venom Wing Dragon | `5148778` | [Scripts/c5148778.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c5148778.lua) | 1 |
| Amazoness Swordmaster | `90139089` | [Scripts/c90139089.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c90139089.lua) | 1 |
| Starving Venom Fusion Dragon, Four Heavenly Dragons | `27118421` | [Scripts/c27118421.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c27118421.lua) | 1 |
| Sacred Beasts Combined Assault | `50147815` | [Scripts/c50147815.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c50147815.lua) | 1 |
| Dracotail Mululu | `7375867` | [Scripts/c7375867.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c7375867.lua) | 1 |
| Cyber Dragon, the Luminous Mech Dragon | `66664203` | [Scripts/c66664203.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c66664203.lua) | 1 |
| Power Tool Braver Dragon | `63265554` | [Scripts/c63265554.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c63265554.lua) | 1 |
| B.L.A.C.K. Parfait | `65276253` | [Scripts/c65276253.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c65276253.lua) | 1 |
| Power of the Duelist | `71599345` | [Scripts/c71599345.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c71599345.lua) | 1 |
| Astrazma Urania | `18738846` | [Scripts/c18738846.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c18738846.lua) | 1 |
| Clear Wing Fast Dragon | `90036274` | [Scripts/c90036274.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c90036274.lua) | 1 |
| Unchained Soul of Abominable Rage | `21419436` | [Scripts/c21419436.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c21419436.lua) | 1 |
| Elfnotes: Rhapsodia of Madness | `24092792` | [Scripts/c24092792.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c24092792.lua) | 1 |
| Traptrix Atypus | `48183890` | [Scripts/c48183890.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c48183890.lua) | 1 |
| Radiant Typhoon Mandate | `53813120` | [Scripts/c53813120.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c53813120.lua) | 1 |
| Angelechy Verdict | `48340269` | [Scripts/c48340269.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c48340269.lua) | 1 |
| Weaver of Fairy Tails | `78021082` | [Scripts/c78021082.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c78021082.lua) | 1 |
| ...and 206 more |  |  |  |

## Script Examples

### El Shaddoll Apkallone (`50907446`)

Source: [Scripts/c50907446.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c50907446.lua)

```lua
	local tc=Duel.GetFirstTarget()
	if tc:IsFaceup() and tc:IsRelateToEffect(e) and tc:IsCanBeDisabledByEffect(e,false) then
		Duel.NegateRelatedChain(tc,RESET_TURN_SET)
		local e1=Effect.CreateEffect(c)
		e1:SetType(EFFECT_TYPE_SINGLE)
```

### Splendor of the Winter Raven Witch (`5837376`)

Source: [Scripts/c5837376.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c5837376.lua)

```lua
		local tc=Duel.GetFirstTarget()
		if tc:IsFaceup() and tc:IsRelateToChain() and tc:IsCanBeDisabledByEffect(e,false) then
			Duel.NegateRelatedChain(tc,RESET_TURN_SET)
			local e1=Effect.CreateEffect(c)
			e1:SetType(EFFECT_TYPE_SINGLE)
```

### D/D/D/D Dimensional King Arc Crisis (`71398055`)

Source: [Scripts/c71398055.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c71398055.lua)

```lua
	local g=Duel.GetMatchingGroup(aux.NegateMonsterFilter,tp,0,LOCATION_MZONE,nil)
	for tc in aux.Next(g) do
		Duel.NegateRelatedChain(tc,RESET_TURN_SET)
		local e1=Effect.CreateEffect(e:GetHandler())
		e1:SetType(EFFECT_TYPE_SINGLE)
```
