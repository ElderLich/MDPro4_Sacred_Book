# Duel.EquipComplete

## Signature

```lua
Duel.EquipComplete() -> void
```

## Description

Completes a batch of step equips created with Duel.Equip(..., true) by enabling the equipped cards and raising the equip events.

## How To Use It

Use this only after one or more `Duel.Equip(..., true)` step equips.

It enables the equipped cards and raises the equip events as one completed procedure:

```lua
if Duel.Equip(tp,ec,tc,true,true) then
    -- more step equips can be added here
    Duel.EquipComplete()
end
```

## Related Functions

- [Duel.Equip](/api/functions/Duel/Equip)

## Source

- [`libduel.cpp:4909`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L4909)
- [`Define/def.lua:2320`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L2320)

## Guided Examples

Learn how to use this function in context:

- [Equip Spells and Equip Cards](/learn/equip-spells)

## Used By

[Explore 19 Standard card scripts referencing `Duel.EquipComplete`](/tools/script-explorer?format=standard&mode=code&q=Duel.EquipComplete).

::: details Browse 19 matching cards

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| [Shining Draw](/examples/cards/35906693) | `35906693` | [Scripts/c35906693.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c35906693.lua) | 1 |
| Power Tool Braver Dragon | `63265554` | [Scripts/c63265554.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c63265554.lua) | 1 |
| Dragunity Arma Gram | `53184342` | [Scripts/c53184342.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c53184342.lua) | 1 |
| Sea Lancer | `22842214` | [Scripts/c22842214.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c22842214.lua) | 1 |
| Super Armored Robot Armed Black Iron "C" | `77754169` | [Scripts/c77754169.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c77754169.lua) | 1 |
| Sacred Noble Knight of King Artorigus | `10613952` | [Scripts/c10613952.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c10613952.lua) | 1 |
| Jupiter the Power Patron of Destruction | `68231287` | [Scripts/c68231287.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c68231287.lua) | 1 |
| Arsenal Audit | `49652661` | [Scripts/c49652661.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c49652661.lua) | 1 |
| Therion Irregular | `75290703` | [Scripts/c75290703.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c75290703.lua) | 1 |
| Artorigus, King of the Noble Knights | `21223277` | [Scripts/c21223277.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c21223277.lua) | 1 |
| Gold Pride - Pin Baller | `28497830` | [Scripts/c28497830.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c28497830.lua) | 1 |
| Metalhold the Moving Blockade | `42237854` | [Scripts/c42237854.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c42237854.lua) | 1 |
| Marincess Battle Ocean | `91027843` | [Scripts/c91027843.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c91027843.lua) | 1 |
| Boot-Up Corporal - Command Dynamo | `938717` | [Scripts/c938717.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c938717.lua) | 1 |
| Phantasm Spiral Battle | `34302287` | [Scripts/c34302287.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c34302287.lua) | 1 |
| Dragunity Knight - Barcha | `25682811` | [Scripts/c25682811.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c25682811.lua) | 1 |
| Sword Hunter | `51345461` | [Scripts/c51345461.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c51345461.lua) | 1 |
| Gilford the Legend | `69933858` | [Scripts/c69933858.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c69933858.lua) | 1 |
| Collected Power | `7565547` | [Scripts/c7565547.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c7565547.lua) | 1 |

:::

## Script Examples

### Shining Draw (`35906693`)

Source: [Scripts/c35906693.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c35906693.lua)

```lua
		ec=sg:GetNext()
	end
	Duel.EquipComplete()
end
function c35906693.eqlimit(e,c)
```

### Power Tool Braver Dragon (`63265554`)

Source: [Scripts/c63265554.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c63265554.lua)

```lua
		tc=sg:GetNext()
	end
	Duel.EquipComplete()
end
function c63265554.pncon(e,tp,eg,ep,ev,re,r,rp)
```

### Dragunity Arma Gram (`53184342`)

Source: [Scripts/c53184342.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c53184342.lua)

```lua
			tc=sg:GetNext()
		end
		Duel.EquipComplete()
	end
end
```
