# RushDuel.AttachBattleRedirect

Alias: `RD.AttachBattleRedirect`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.AttachBattleRedirect(e, card, value, desc, reset, forced)
```

## Description

Registers and returns a redirection effect for monsters card destroys in battle. Supply the destination as value.

### Upstream source comment

```text
赋予: 战破重定向
```


## Source

[`Rush/Utilities/RDAttach.lua:38`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDAttach.lua#L38)

```lua
function RushDuel.AttachBattleRedirect(e, card, value, desc, reset, forced)
    return RushDuel.CreateSingleEffect(e, desc, card, EFFECT_BATTLE_DESTROY_REDIRECT, value, reset, forced)
end
```
