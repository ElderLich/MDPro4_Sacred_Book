# Card.GetEquipGroup

## Signature

```lua
Card.GetEquipGroup(Card c) -> Group
```

## Description

Returns the Equip Cards currently equipped to c as a Group.

## Parameters

- `c` `Card`

## Returns

- `Group`

## Source

- [`libcard.cpp:3575`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3575)
- [`Define/def.lua:879`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L879)

## Guided Examples

Learn how to use this function in context:

- [Equip Spells and Equip Cards](/learn/equip-spells)

## Used By

[Explore 63 Standard card scripts referencing `Card.GetEquipGroup`](/tools/script-explorer?format=standard&mode=code&q=Card.GetEquipGroup).

::: details Browse 24 matching cards

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| DoomZ XII Zero - Drastea | `92472273` | [Scripts/c92472273.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c92472273.lua) | 2 |
| Power Tool Braver Dragon | `63265554` | [Scripts/c63265554.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c63265554.lua) | 1 |
| Cyberdark End Dragon | `37542782` | [Scripts/c37542782.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c37542782.lua) | 1 |
| Dragunity Arma Leyvaten | `63487632` | [Scripts/c63487632.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c63487632.lua) | 2 |
| Allure Dance | `68316358` | [Scripts/c68316358.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c68316358.lua) | 1 |
| Shadowreaver Knight 21 | `95506252` | [Scripts/c95506252.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c95506252.lua) | 2 |
| ZW - Dragonic Halberd | `2896663` | [Scripts/c2896663.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c2896663.lua) | 2 |
| DoomZ Command "D.O.O.M.D.U.R.G." | `68831625` | [Scripts/c68831625.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c68831625.lua) | 1 |
| Blue-Eyes Tyrant Dragon | `11443677` | [Scripts/c11443677.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c11443677.lua) | 1 |
| DoomZ V Five - Amalthe | `28877382` | [Scripts/c28877382.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c28877382.lua) | 2 |
| Fiendsmith's Desirae | `82135803` | [Scripts/c82135803.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c82135803.lua) | 2 |
| Millennium-Eyes Restrict | `41578483` | [Scripts/c41578483.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c41578483.lua) | 5 |
| Number 6: Chronomaly Atlandis | `9161357` | [Scripts/c9161357.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c9161357.lua) | 1 |
| Reincarnation Unveiling Mail | `68663427` | [Scripts/c68663427.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c68663427.lua) | 2 |
| Therion "Reaper" Fum | `21727231` | [Scripts/c21727231.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c21727231.lua) | 1 |
| Nightmare-Eyes Restrict | `30138615` | [Scripts/c30138615.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c30138615.lua) | 1 |
| Zaralaam the Dark Palace | `64230128` | [Scripts/c64230128.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c64230128.lua) | 1 |
| Necroquip Princess | `93860227` | [Scripts/c93860227.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c93860227.lua) | 1 |
| Ultimate Leo Utopia Ray | `68679595` | [Scripts/c68679595.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c68679595.lua) | 1 |
| DoomZ VII Seven - Elara | `54265980` | [Scripts/c54265980.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c54265980.lua) | 2 |
| Plunder Patrollship Lys | `18832779` | [Scripts/c18832779.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c18832779.lua) | 1 |
| Therion "Lily" Borea | `83610035` | [Scripts/c83610035.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c83610035.lua) | 1 |
| Fiendsmith's Agnumday | `32991300` | [Scripts/c32991300.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c32991300.lua) | 1 |
| Evil Eye Repose | `79400597` | [Scripts/c79400597.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c79400597.lua) | 2 |

:::

## Script Examples

### DoomZ XII Zero - Drastea (`92472273`)

Source: [Scripts/c92472273.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c92472273.lua)

```lua
end
function s.xyzcon(e,tp,eg,ep,ev,re,r,rp)
	local g=e:GetHandler():GetEquipGroup()
	return g:GetCount()>0 and not g:IsExists(aux.NOT(Card.IsCanOverlay),1,nil)
end
```

### Power Tool Braver Dragon (`63265554`)

Source: [Scripts/c63265554.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c63265554.lua)

```lua
function c63265554.pncost(e,tp,eg,ep,ev,re,r,rp,chk)
	local c=e:GetHandler()
	local cg=c:GetEquipGroup()
	if chk==0 then return cg:IsExists(c63265554.cfilter,1,nil,tp) end
	Duel.Hint(HINT_SELECTMSG,tp,HINTMSG_TOGRAVE)
```

### Cyberdark End Dragon (`37542782`)

Source: [Scripts/c37542782.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c37542782.lua)

```lua
function c37542782.hspfilter(c,tp,sc)
	return c:IsLevelBelow(10) and c:IsSetCard(0x4093) and c:IsFusionType(TYPE_FUSION)
		and c:IsControler(tp) and c:GetEquipGroup():IsExists(c37542782.eqspfilter,1,nil) and Duel.GetLocationCountFromEx(tp,tp,c,sc)>0
		and c:IsCanBeFusionMaterial(sc,SUMMON_TYPE_SPECIAL)
end
```
