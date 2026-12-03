# RushDuel.AttachCannotToHandEffect

Alias: `RD.AttachCannotToHandEffect`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.AttachCannotToHandEffect(e, card, value, desc, reset, forced)
```

## Description

Grants card protection checked by Rush effects that would send it to the hand. A value of 1 blocks the move and a callback can restrict which effects it blocks. Returns the registered protection.

### Upstream source comment

```text
赋予: 不会因效果回到手卡
```


## Source

[`Rush/Utilities/RDAttach.lua:91`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDAttach.lua#L91)

```lua
function RushDuel.AttachCannotToHandEffect(e, card, value, desc, reset, forced)
    return RushDuel.CreateSingleEffect(e, desc, card, EFFECT_CANNOT_TO_HAND_EFFECT, value, reset, forced)
end
```

## Used By

[Explore 1 Rush card script referencing `RushDuel.AttachCannotToHandEffect`](/tools/script-explorer?format=rush&mode=code&q=RushDuel.AttachCannotToHandEffect).

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| [Lufer the Symbol of the Devils](/examples/rush-cards/120309059) | `120309059` | [Rush/Scripts/c120309059.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120309059.lua) | 1 |

## Script Examples

### Lufer the Symbol of the Devils (`120309059`)

Source: [Rush/Scripts/c120309059.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120309059.lua)

```lua
		g:ForEach(function(tc)
			RD.AttachEffectIndes(e,tc,cm.indval,aux.Stringid(m,2),reset)
			RD.AttachCannotToHandEffect(e,tc,1,aux.Stringid(m,3),reset)
			RD.AttachCannotToDeckEffect(e,tc,1,aux.Stringid(m,4),reset)
		end)
```
