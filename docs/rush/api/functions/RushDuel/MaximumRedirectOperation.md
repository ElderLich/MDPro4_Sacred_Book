# RushDuel.MaximumRedirectOperation

Alias: `RD.MaximumRedirectOperation`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.MaximumRedirectOperation(e, tp, eg, ep, ev, re, r, rp)
```

## Description

Handles a bottom-of-Deck battle redirect by gathering the center and attached pieces on top, having the recorded player order them, then moving all three to the bottom. Releases the saved Group afterward.


## Source

[`Rush/Utilities/RDMaximum.lua:157`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDMaximum.lua#L157)

```lua
function RushDuel.MaximumRedirectOperation(e, tp, eg, ep, ev, re, r, rp)
    local og = e:GetLabelObject():GetLabelObject()
    local loc, p = e:GetLabelObject():GetLabel()
    if loc == LOCATION_DECKBOT then
        Duel.SendtoDeck(og, nil, SEQ_DECKTOP, REASON_BATTLE)
	    Duel.MoveSequence(e:GetHandler(), SEQ_DECKTOP)
        Duel.SortDecktop(p, tp, 3)
        for i = 1, 3 do
			local tc = Duel.GetDecktopGroup(tp, 1):GetFirst()
			Duel.MoveSequence(tc,SEQ_DECKBOTTOM)
		end
    end
    og:DeleteGroup()
end
```

## Used By

The Rush library uses this helper inside [`RushDuel.AddMaximumProcedure`](/rush/api/functions/RushDuel/AddMaximumProcedure).

```lua
e4:SetOperation(RushDuel.MaximumRedirectOperation)
```

[Read the call in RDMaximum.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDMaximum.lua#L82)
