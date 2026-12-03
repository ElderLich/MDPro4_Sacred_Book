# RushDuel.MaximumMonsterAtk

Alias: `RD.MaximumMonsterAtk`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.MaximumMonsterAtk(e, c)
```

## Description

Tests whether the card is a monster in Maximum Mode currently in face-up Attack Position, for effects that prevent position changes.


## Source

[`Rush/Utilities/RDMaximum.lua:32`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDMaximum.lua#L32)

```lua
function RushDuel.MaximumMonsterAtk(e, c)
    return c:IsPosition(POS_FACEUP_ATTACK) and RushDuel.MaximumMonster(e, c)
end
```

## Used By

The Rush library uses this helper inside [`RushDuel.InitMaximum`](/rush/api/functions/RushDuel/InitMaximum).

```lua
e3:SetTarget(RushDuel.MaximumMonsterAtk)
```

[Read the call in RDMaximum.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDMaximum.lua#L23)
