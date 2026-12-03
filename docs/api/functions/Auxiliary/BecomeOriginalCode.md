# Auxiliary.BecomeOriginalCode

## Signature

```lua
Auxiliary.BecomeOriginalCode(Card c, Card tc, [int reset]) -> Effect
```

## Description

Registers an EFFECT_CHANGE_CODE effect on c so its code becomes tc's original rule code until reset; reset defaults to standard event reset through the End Phase.

## Parameters

- `c` `Card`
- `tc` `Card`
- `reset` `int` optional - defult: RESET_EVENT+RESETS_STANDARD+RESET_PHASE+PHASE_END

## Returns

- `Effect`

## Source

- [`Utilities/utility.lua:2010`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Utilities/utility.lua#L2010)

## Used By

[Explore 1 Standard card script referencing `Auxiliary.BecomeOriginalCode`](/tools/script-explorer?format=standard&mode=code&q=Auxiliary.BecomeOriginalCode).

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Phantom of Chaos | `30312361` | [Scripts/c30312361.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c30312361.lua) | 1 |

## Script Examples

### Phantom of Chaos (`30312361`)

Source: [Scripts/c30312361.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c30312361.lua)

```lua
		local code=tc:GetOriginalCode()
		local ba=tc:GetBaseAttack()
		local e1=aux.BecomeOriginalCode(c,tc)
		local e2=Effect.CreateEffect(c)
		e2:SetType(EFFECT_TYPE_SINGLE)
```
