# Duel.IsChainNegatable

## Signature

```lua
Duel.IsChainNegatable(int chainc) -> bool
```

## Description

Compatibility check for whether chainc's activation can be negated.
In this MDPro4 core binding, the function currently returns true for any chain count.
Local scripts still call it in negation conditions so the script expresses the intended activation-legality check.
Use it with Duel.NegateActivation, not as a substitute for effect-negation checks such as Duel.IsChainDisablable.

## How To Use It

Use this in activation-negation conditions to express that the responding effect only works on a Chain Link whose activation can be negated.

```lua
return Duel.IsChainNegatable(ev)
```

In the current MDPro4 core binding this function returns true for any chain count, but local scripts still use it as the activation-negation legality marker. Use `Duel.IsChainDisablable` when the operation is effect negation rather than activation negation.

## Related Functions

- [Duel.NegateActivation](/api/functions/Duel/NegateActivation)
- [Duel.GetCurrentChain](/api/functions/Duel/GetCurrentChain)
- [Duel.IsChainDisablable](/api/functions/Duel/IsChainDisablable)

## Parameters

- `chainc` `int` - Chain Link number to test, commonly the ev argument in an EVENT_CHAINING condition.

## Returns

- `bool` - true when this binding considers that Chain Link's activation negatable.

## Source

- [`libduel.cpp:5065`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L5065)
- [`Define/def.lua:3463`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L3463)

## Guided Examples

Learn how to use this function in context:

- [Activated Effects](/learn/activated-effects)
- [Activation Legality](/learn/activation-legality)
- [Chain Timing And Activation Windows](/learn/chain-timing-and-activation-windows)
- [Counter Traps](/learn/counter-traps)
- [Negation And Immunity](/learn/negation-and-immunity)
- [Trap Card Patterns](/learn/trap-card-patterns)

## Used By

[Explore 390 Standard card scripts referencing `Duel.IsChainNegatable`](/tools/script-explorer?format=standard&mode=code&q=Duel.IsChainNegatable).

::: details Browse 24 matching cards

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| [Omega Vidolium the Power Patron of Heaven's End](/examples/cards/90917401) | `90917401` | [Scripts/c90917401.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c90917401.lua) | 1 |
| [Enneacraft - Archa.TAIL](/examples/cards/81237046) | `81237046` | [Scripts/c81237046.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c81237046.lua) | 1 |
| [Enneacraft - Atil.SPIA](/examples/cards/71801447) | `71801447` | [Scripts/c71801447.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c71801447.lua) | 2 |
| [Shooting Majestic Star Dragon](/examples/cards/40939228) | `40939228` | [Scripts/c40939228.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c40939228.lua) | 1 |
| Red-Eyes Slash Dragon | `21140872` | [Scripts/c21140872.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c21140872.lua) | 1 |
| Dragon Master Magia | `12381100` | [Scripts/c12381100.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c12381100.lua) | 1 |
| A-to-Z-Dragon Buster Cannon | `65172015` | [Scripts/c65172015.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c65172015.lua) | 1 |
| Arms of Genex Return Zero | `61775475` | [Scripts/c61775475.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c61775475.lua) | 1 |
| Ursarctic Grand Chariot | `80086070` | [Scripts/c80086070.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c80086070.lua) | 1 |
| Frightfur March | `74416026` | [Scripts/c74416026.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c74416026.lua) | 1 |
| Toadally Awesome | `90809975` | [Scripts/c90809975.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c90809975.lua) | 1 |
| Endymion, the Mighty Master of Magic | `3611830` | [Scripts/c3611830.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c3611830.lua) | 1 |
| All-Eyes Phantom Dragon | `70335319` | [Scripts/c70335319.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c70335319.lua) | 1 |
| Drytron Meteonis DA Draconids | `56863746` | [Scripts/c56863746.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c56863746.lua) | 1 |
| Emperor Charles the Great | `97864322` | [Scripts/c97864322.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c97864322.lua) | 1 |
| Whisker Blitzclique | `85523502` | [Scripts/c85523502.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c85523502.lua) | 1 |
| Machina Ruinforce | `46033517` | [Scripts/c46033517.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c46033517.lua) | 1 |
| Allied Code Talker @Ignister | `39138610` | [Scripts/c39138610.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c39138610.lua) | 1 |
| Loki, Lord of the Aesir | `67098114` | [Scripts/c67098114.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c67098114.lua) | 1 |
| Vampire Voivode | `4918855` | [Scripts/c4918855.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c4918855.lua) | 1 |
| Eclipse, Dragon Ruler of Catastrophes | `30350202` | [Scripts/c30350202.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c30350202.lua) | 1 |
| Reinzwurm Giriakarma | `65866932` | [Scripts/c65866932.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c65866932.lua) | 1 |
| Arcana Extra Joker | `64454614` | [Scripts/c64454614.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c64454614.lua) | 1 |
| Fire King Avatar Arvata | `18621798` | [Scripts/c18621798.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c18621798.lua) | 1 |

:::

## Script Examples

### Omega Vidolium the Power Patron of Heaven's End (`90917401`)

Source: [Scripts/c90917401.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c90917401.lua)

```lua
function s.negcon(e,tp,eg,ep,ev,re,r,rp)
	local race=Duel.GetChainInfo(ev,CHAININFO_TRIGGERING_RACE)
	return rp==1-tp and not e:GetHandler():IsStatus(STATUS_BATTLE_DESTROYED) and Duel.IsChainNegatable(ev) and re:IsActiveType(TYPE_MONSTER)
		and Duel.IsExistingMatchingCard(s.ctfilter,tp,0,LOCATION_MZONE,2,nil,race)
end
```

### Enneacraft - Archa.TAIL (`81237046`)

Source: [Scripts/c81237046.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c81237046.lua)

```lua
end
function s.indcon(e,tp,eg,ep,ev,re,r,rp)
	if e:GetHandler():IsStatus(STATUS_BATTLE_DESTROYED) or not Duel.IsChainNegatable(ev) then return false end
	if re:IsHasCategory(CATEGORY_NEGATE)
		and Duel.GetChainInfo(ev-1,CHAININFO_TRIGGERING_EFFECT):IsHasType(EFFECT_TYPE_ACTIVATE) then return false end
```

### Enneacraft - Atil.SPIA (`71801447`)

Source: [Scripts/c71801447.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c71801447.lua)

```lua
	for i=1,ev do
		local tgp=Duel.GetChainInfo(i,CHAININFO_TRIGGERING_PLAYER)
		if tgp~=tp and Duel.IsChainNegatable(i) then
			return Duel.GetCurrentChain()>2
		end
```
