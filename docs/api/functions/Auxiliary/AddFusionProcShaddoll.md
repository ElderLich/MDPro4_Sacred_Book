# Auxiliary.AddFusionProcShaddoll

## Signature

```lua
Auxiliary.AddFusionProcShaddoll(Card c, int attr) -> void
```

## Description

Registers the Shaddoll Fusion Material procedure requiring one Shaddoll material and one material with attr as Fusion Attribute.

## Parameters

- `c` `Card`
- `attr` `int`

## Source

- [`Utilities/procedure.lua:1337`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Utilities/procedure.lua#L1337)

## Guided Examples

Learn how to use this function in context:

- [Fusion Procedure Guide](/learn/fusion-procedure)

## Used By

[Explore 7 Standard card scripts referencing `Auxiliary.AddFusionProcShaddoll`](/tools/script-explorer?format=standard&mode=code&q=Auxiliary.AddFusionProcShaddoll).

::: details Browse 7 matching cards

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Reeshaddoll Wendikuruhu | `8852158` | [Scripts/c8852158.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c8852158.lua) | 1 |
| El Shaddoll Shekhinaga | `74822425` | [Scripts/c74822425.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c74822425.lua) | 1 |
| El Shaddoll Construct | `20366274` | [Scripts/c20366274.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c20366274.lua) | 1 |
| El Shaddoll Grysta | `48424886` | [Scripts/c48424886.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c48424886.lua) | 1 |
| El Shaddoll Wendigo | `74009824` | [Scripts/c74009824.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c74009824.lua) | 1 |
| El Shaddoll Winda | `94977269` | [Scripts/c94977269.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c94977269.lua) | 1 |
| El Shaddoll Anoyatyllis | `19261966` | [Scripts/c19261966.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c19261966.lua) | 1 |

:::

## Script Examples

### Reeshaddoll Wendikuruhu (`8852158`)

Source: [Scripts/c8852158.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c8852158.lua)

```lua
	c:EnableReviveLimit()
	--fusion
	aux.AddFusionProcShaddoll(c,ATTRIBUTE_WIND)
	--cannot spsummon
	local e1=Effect.CreateEffect(c)
```

### El Shaddoll Shekhinaga (`74822425`)

Source: [Scripts/c74822425.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c74822425.lua)

```lua
	--fusion material
	c:EnableReviveLimit()
	aux.AddFusionProcShaddoll(c,ATTRIBUTE_EARTH)
	--cannot spsummon
	local e2=Effect.CreateEffect(c)
```

### El Shaddoll Construct (`20366274`)

Source: [Scripts/c20366274.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c20366274.lua)

```lua
	--fusion material
	c:EnableReviveLimit()
	aux.AddFusionProcShaddoll(c,ATTRIBUTE_LIGHT)
	--cannot spsummon
	local e2=Effect.CreateEffect(c)
```
