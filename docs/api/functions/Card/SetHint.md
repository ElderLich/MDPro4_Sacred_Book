# Card.SetHint

## Signature

```lua
Card.SetHint(Card c, int type, int value) -> void
```

## Description

Sends a client card-hint message for c with hint type and value; types at or above CHINT_DESC_ADD are ignored.

## Parameters

- `c` `Card`
- `type` `int`
- `value` `int`

## Source

- [`libcard.cpp:3713`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3713)
- [`Define/def.lua:1799`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L1799)

## Used By

[Explore 8 Standard card scripts referencing `Card.SetHint`](/tools/script-explorer?format=standard&mode=code&q=Card.SetHint).

::: details Browse 8 matching cards

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Nephe Shaddoll Fusion | `60226558` | [Scripts/c60226558.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c60226558.lua) | 1 |
| Maple Maiden | `73104892` | [Scripts/c73104892.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c73104892.lua) | 1 |
| Tualatin | `27769400` | [Scripts/c27769400.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c27769400.lua) | 1 |
| Mirror Resonator | `40159926` | [Scripts/c40159926.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c40159926.lua) | 1 |
| Genomix Fighter | `42155488` | [Scripts/c42155488.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c42155488.lua) | 1 |
| Cloak and Dagger | `8323633` | [Scripts/c8323633.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c8323633.lua) | 1 |
| Prohibition | `43711255` | [Scripts/c43711255.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c43711255.lua) | 1 |
| Final Countdown | `95308449` | [Scripts/c95308449.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c95308449.lua) | 1 |

:::

## Script Examples

### Nephe Shaddoll Fusion (`60226558`)

Source: [Scripts/c60226558.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c60226558.lua)

```lua
		e1:SetReset(RESET_EVENT+RESETS_STANDARD)
		c:RegisterEffect(e1)
		c:SetHint(CHINT_ATTRIBUTE,att)
	end
end
```

### Maple Maiden (`73104892`)

Source: [Scripts/c73104892.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c73104892.lua)

```lua
		e1:SetReset(RESET_EVENT+RESETS_STANDARD+RESET_DISABLE)
		c:RegisterEffect(e1)
		c:SetHint(CHINT_ATTRIBUTE,att)
	end
end
```

### Tualatin (`27769400`)

Source: [Scripts/c27769400.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c27769400.lua)

```lua
	Duel.Destroy(g,REASON_EFFECT)
	if c:IsRelateToEffect(e) then
		c:SetHint(CHINT_ATTRIBUTE,rc)
		local e1=Effect.CreateEffect(c)
		e1:SetType(EFFECT_TYPE_FIELD)
```
