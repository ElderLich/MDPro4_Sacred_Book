# RushDuel.AttachCannotTrigger

Alias: `RD.AttachCannotTrigger`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.AttachCannotTrigger(e, card, desc, reset, forced)
```

## Description

Registers and returns an effect preventing card from activating its effects until reset.

### Upstream source comment

```text
赋予: 不能发动效果
```


## Source

[`Rush/Utilities/RDAttach.lua:194`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDAttach.lua#L194)

```lua
function RushDuel.AttachCannotTrigger(e, card, desc, reset, forced)
    return RushDuel.CreateSingleEffect(e, desc, card, EFFECT_CANNOT_TRIGGER, nil, reset, forced)
end
```
