# RushDuel.MultiChooseEffectTarget

Alias: `RD.MultiChooseEffectTarget`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.MultiChooseEffectTarget(target)
```

## Description

Returns the supplied target callback unchanged. With no callback it supplies one that passes the activation check and shows the chosen option's description to the opponent.


## Source

[`Rush/Utilities/RDBase.lua:265`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDBase.lua#L265)

```lua
function RushDuel.MultiChooseEffectTarget(target)
    if target ~= nil then
        return target
    else
        return function(e, tp, eg, ep, ev, re, r, rp, chk)
            if chk == 0 then
                return true
            end
            Duel.Hint(HINT_OPSELECTED, 1 - tp, e:GetDescription())
        end
    end
end
```

## Used By

The Rush library uses this helper inside [`RushDuel.CreateMultiChooseEffect`](/rush/api/functions/RushDuel/CreateMultiChooseEffect).

```lua
e1:SetTarget(RushDuel.MultiChooseEffectTarget(target1))
```

[Read the call in RDBase.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDBase.lua#L208)

Also used by [`RushDuel.CreateMultiChooseEffect3`](/rush/api/functions/RushDuel/CreateMultiChooseEffect3), [`RushDuel.CreateMultiChooseEffectSpell`](/rush/api/functions/RushDuel/CreateMultiChooseEffectSpell).
