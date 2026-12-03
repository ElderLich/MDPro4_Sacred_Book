# Duel.GetFlagEffectLabel

## Signature

```lua
Duel.GetFlagEffectLabel(int player, int code) -> int|nil,int...
```

## Description

Returns the label values stored on player flag effects with code.
If no matching flag effect exists, the core returns nil; if multiple matching flag effects exist, it returns one label value for each. A matching flag effect with no label returns 0 for that slot.

## How To Use It

Use this to read integer labels stored on player markers.

```lua
local label=Duel.GetFlagEffectLabel(tp,id)
```

If no marker exists, this returns nil. If several matching markers exist, the local binding returns one label value for each marker.

## Related Functions

- [Duel.RegisterFlagEffect](/api/functions/Duel/RegisterFlagEffect)
- [Duel.GetFlagEffect](/api/functions/Duel/GetFlagEffect)
- [Duel.ResetFlagEffect](/api/functions/Duel/ResetFlagEffect)

## Parameters

- `player` `int` - Player whose player flag effects are inspected.
- `code` `int` - Flag-effect code; the core masks it with MAX_CARD_ID and adds EFFECT_FLAG_EFFECT.

## Returns

- `int|nil` - First matching label, or nil if player is invalid or no matching flag effect exists.
- `int...` - Additional matching labels; a matching effect with no label contributes 0.

## Source

- [`libduel.cpp:4861`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L4861)
- [`Define/def.lua:1913`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L1913)

## Used By

[Explore 7 Standard card scripts referencing `Duel.GetFlagEffectLabel`](/tools/script-explorer?format=standard&mode=code&q=Duel.GetFlagEffectLabel).

::: details Browse 7 matching cards

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Trirealm Rift Verdict | `65195679` | [Scripts/c65195679.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c65195679.lua) | 2 |
| Power of the Duelist | `71599345` | [Scripts/c71599345.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c71599345.lua) | 2 |
| Mayakashi Mayhem | `41867019` | [Scripts/c41867019.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c41867019.lua) | 2 |
| You and A.I. | `32056070` | [Scripts/c32056070.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c32056070.lua) | 1 |
| Cairngorgon, Antiluminescent Knight | `21501505` | [Scripts/c21501505.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c21501505.lua) | 1 |
| New Frontier | `56787189` | [Scripts/c56787189.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c56787189.lua) | 1 |
| Dimensional Barrier | `83326048` | [Scripts/c83326048.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c83326048.lua) | 2 |

:::

## Script Examples

### Trirealm Rift Verdict (`65195679`)

Source: [Scripts/c65195679.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c65195679.lua)

```lua
end
function s.spfilter(c,e,tp,ec,ft)
	return c:IsFacedown() and c:IsSetCard(0x1ed) and c:IsAttribute(ec:GetAttribute()) and not c:IsAttribute(Duel.GetFlagEffectLabel(tp,id))
		and (c:IsAbleToHand() or (ft>0 and c:IsCanBeSpecialSummoned(e,0,tp,false,false)))
end
```

### Power of the Duelist (`71599345`)

Source: [Scripts/c71599345.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c71599345.lua)

```lua
		local loc,attr=Duel.GetChainInfo(ev,CHAININFO_TRIGGERING_LOCATION,CHAININFO_TRIGGERING_ATTRIBUTE)
		if (loc&LOCATION_MZONE+LOCATION_GRAVE)~=0 then
			local label=Duel.GetFlagEffectLabel(rp,id)
			if label then
				Duel.SetFlagEffectLabel(rp,id,label|attr)
```

### Mayakashi Mayhem (`41867019`)

Source: [Scripts/c41867019.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c41867019.lua)

```lua
			Duel.RegisterFlagEffect(tp,41867019,RESET_PHASE+PHASE_END,0,1)
		end
		local flag=Duel.GetFlagEffectLabel(tp,41867019)
		local b1=Duel.IsPlayerCanDraw(tp,1) and bit.band(flag,0x1)==0
		local b2=Duel.IsExistingMatchingCard(c41867019.setfilter,tp,LOCATION_DECK,0,1,nil) and bit.band(flag,0x2)==0
```
