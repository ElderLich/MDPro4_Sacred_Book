# RushDuel.MaximumRedirectOperation

Alias: `RD.MaximumRedirectOperation`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.MaximumRedirectOperation(any e, any tp, any eg, any ep, any ev, any re, any r, any rp) -> any
```

## Description

Rush Duel helper declared in `RDMaximum.lua`. Its argument names are extracted from the pinned source; parameter and return types have not yet been reviewed.

## Parameters

- `e` `any`: Type and behavior are not yet reviewed; see the source.
- `tp` `any`: Type and behavior are not yet reviewed; see the source.
- `eg` `any`: Type and behavior are not yet reviewed; see the source.
- `ep` `any`: Type and behavior are not yet reviewed; see the source.
- `ev` `any`: Type and behavior are not yet reviewed; see the source.
- `re` `any`: Type and behavior are not yet reviewed; see the source.
- `r` `any`: Type and behavior are not yet reviewed; see the source.
- `rp` `any`: Type and behavior are not yet reviewed; see the source.

## Returns

- `any`: Return contract has not been reviewed; inspect the source below.

## Source

`Rush/Utilities/RDMaximum.lua:157`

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

Generated from the local `Rush/Scripts/` folder and `rush_cards.cdb`.

No indexed local card script currently calls this function.

This can mean the function is unused in the current script set, is only called through an alias, or is available for future/manual scripts.
