# RushDuel.AttachCannotToDeckEffect

Alias: `RD.AttachCannotToDeckEffect`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.AttachCannotToDeckEffect(e, card, value, desc, reset, forced)
```

## Description

Grants card protection checked by Rush effects that would return it to the Deck or Extra Deck. A value of 1 blocks the move and a callback can restrict which effects it blocks. Returns the registered protection.

### Upstream source comment

```text
赋予: 不会因效果回到手卡
```


## Source

[`Rush/Utilities/RDAttach.lua:95`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDAttach.lua#L95)

```lua
function RushDuel.AttachCannotToDeckEffect(e, card, value, desc, reset, forced)
    return RushDuel.CreateSingleEffect(e, desc, card, EFFECT_CANNOT_TO_DECK_EFFECT, value, reset, forced)
end
```

## Used By

[Explore 1 Rush card script referencing `RushDuel.AttachCannotToDeckEffect`](/tools/script-explorer?format=rush&mode=code&q=RushDuel.AttachCannotToDeckEffect).

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| [Lufer the Symbol of the Devils](/examples/rush-cards/120309059) | `120309059` | [Rush/Scripts/c120309059.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120309059.lua) | 1 |

## Script Examples

### Lufer the Symbol of the Devils (`120309059`)

Source: [Rush/Scripts/c120309059.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120309059.lua)

```lua
			RD.AttachEffectIndes(e,tc,cm.indval,aux.Stringid(m,2),reset)
			RD.AttachCannotToHandEffect(e,tc,1,aux.Stringid(m,3),reset)
			RD.AttachCannotToDeckEffect(e,tc,1,aux.Stringid(m,4),reset)
		end)
		if Duel.IsExistingMatchingCard(cm.exfilter,tp,LOCATION_GRAVE,0,1,nil) then
```
