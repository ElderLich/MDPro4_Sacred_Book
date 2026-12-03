# Card.GetLinkedGroup

## Signature

```lua
Card.GetLinkedGroup(Card c) -> Group
```

## Description

Returns the cards currently occupying zones linked by c.
Use this when an effect cares about the actual cards in zones pointed to by c's Link Markers.

## Parameters

- `c` `Card`

## Returns

- `Group` - Cards currently in c's linked zones.

## Source

- [`libcard.cpp:3473`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3473)
- [`Define/def.lua:277`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L277)

## Guided Examples

Learn how to use this function in context:

- [Link Procedure Guide](/learn/link-procedure)

## Used By

[Explore 61 Standard card scripts referencing `Card.GetLinkedGroup`](/tools/script-explorer?format=standard&mode=code&q=Card.GetLinkedGroup).

::: details Browse 24 matching cards

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| R.B. Lambda Blade | `17188206` | [Scripts/c17188206.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c17188206.lua) | 1 |
| R.B. Lambda Cannon | `81794107` | [Scripts/c81794107.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c81794107.lua) | 1 |
| Sylvan Dancepione | `21903613` | [Scripts/c21903613.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c21903613.lua) | 2 |
| Cyberse Contract Witch | `37458564` | [Scripts/c37458564.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c37458564.lua) | 2 |
| Cyberse Witch | `11674673` | [Scripts/c11674673.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c11674673.lua) | 1 |
| S-Force Justify | `35334193` | [Scripts/c35334193.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c35334193.lua) | 2 |
| Saryuja Skull Dread | `74997493` | [Scripts/c74997493.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c74997493.lua) | 2 |
| Salamangreat Sunlight Wolf | `87871125` | [Scripts/c87871125.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c87871125.lua) | 1 |
| Maliss ＜P＞ March Hare | `20938824` | [Scripts/c20938824.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c20938824.lua) | 1 |
| Zerrziel, Ruler of the Evil Eyed | `17739335` | [Scripts/c17739335.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c17739335.lua) | 2 |
| Gergonne's End | `59490397` | [Scripts/c59490397.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c59490397.lua) | 2 |
| Qliphort Genius | `22423493` | [Scripts/c22423493.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c22423493.lua) | 1 |
| Rustin Mammoth | `3434362` | [Scripts/c3434362.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c3434362.lua) | 1 |
| Battle Shogun of the Six Samurai | `74752631` | [Scripts/c74752631.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c74752631.lua) | 1 |
| Sunavalon Dryatrentiay | `92770064` | [Scripts/c92770064.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c92770064.lua) | 1 |
| Puzzlomino, the Drop-n-Deleter | `84271823` | [Scripts/c84271823.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c84271823.lua) | 2 |
| Xtra HERO Wonder Driver | `1948619` | [Scripts/c1948619.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c1948619.lua) | 1 |
| Flash Charge Dragon | `95372220` | [Scripts/c95372220.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c95372220.lua) | 3 |
| Subterror Behemoth Fiendess | `74937659` | [Scripts/c74937659.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c74937659.lua) | 1 |
| Trickstar Band Drumatis | `64804137` | [Scripts/c64804137.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c64804137.lua) | 1 |
| Junk Connector | `37337327` | [Scripts/c37337327.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c37337327.lua) | 2 |
| R.B. VALCan Rocket | `79436874` | [Scripts/c79436874.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c79436874.lua) | 1 |
| R.B. Ga10 Driller | `6043161` | [Scripts/c6043161.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c6043161.lua) | 1 |
| Altergeist Hexstia | `1508649` | [Scripts/c1508649.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c1508649.lua) | 2 |

:::

## Script Examples

### R.B. Lambda Blade (`17188206`)

Source: [Scripts/c17188206.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c17188206.lua)

```lua
	local lg2=Group.CreateGroup()
	for lc in aux.Next(lg) do
		lg2:Merge(lc:GetLinkedGroup())
	end
	return lg2 and lg2:IsContains(e:GetHandler()) and Duel.GetTurnPlayer()==1-tp
```

### R.B. Lambda Cannon (`81794107`)

Source: [Scripts/c81794107.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c81794107.lua)

```lua
	local lg2=Group.CreateGroup()
	for lc in aux.Next(lg) do
		lg2:Merge(lc:GetLinkedGroup())
	end
	return lg2 and lg2:IsContains(e:GetHandler())
```

### Sylvan Dancepione (`21903613`)

Source: [Scripts/c21903613.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c21903613.lua)

```lua
end
function c21903613.lvtg(e,tp,eg,ep,ev,re,r,rp,chk,chkc)
	local lg=e:GetHandler():GetLinkedGroup()
	if chkc then return chkc:IsLocation(LOCATION_GRAVE) and chkc:IsControler(tp) and c21903613.lvfilter1(chkc,tp,lg) end
	if chk==0 then return Duel.IsExistingTarget(c21903613.lvfilter1,tp,LOCATION_GRAVE,0,1,nil,tp,lg) end
```
