# Card.GetOwner

## Signature

```lua
Card.GetOwner(Card c) -> int
```

## Description

Returns c's original owner player.

## Parameters

- `c` `Card`

## Returns

- `int`

## Source

- [`libcard.cpp:3510`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3510)
- [`Define/def.lua:479`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L479)

## Guided Examples

Learn how to use this function in context:

- [Control Change](/learn/control-change)

## Used By

Shared method names are attributed using the namespace or evidence of the receiver's type in the Lua source. [Search all uses of `GetOwner`, including unresolved receivers](/tools/script-explorer?format=standard&mode=code&q=GetOwner).

[Explore 76 Standard card scripts referencing `Card.GetOwner`](/tools/script-explorer?format=standard&mode=code&q=Card.GetOwner).

::: details Browse 24 matching cards

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| [Goyo Emperor](/examples/cards/59255742) | `59255742` | [Scripts/c59255742.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c59255742.lua) | 1 |
| [Hecahands Tartaros](/examples/cards/57809669) | `57809669` | [Scripts/c57809669.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c57809669.lua) | 1 |
| [Radiant Typhoon Varuroon, the Marine Eidolon](/examples/cards/39341885) | `39341885` | [Scripts/c39341885.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c39341885.lua) | 5 |
| Black Dragon Ninja | `56562619` | [Scripts/c56562619.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c56562619.lua) | 3 |
| Exosisters Magnifica | `59242457` | [Scripts/c59242457.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c59242457.lua) | 1 |
| Spirit Poacher | `85150300` | [Scripts/c85150300.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c85150300.lua) | 2 |
| Angelechy Problem | `17782288` | [Scripts/c17782288.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c17782288.lua) | 1 |
| Sleepy Scapegoats | `3129527` | [Scripts/c3129527.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c3129527.lua) | 1 |
| Capsule Monster Chess | `24056179` | [Scripts/c24056179.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c24056179.lua) | 4 |
| Snake-Eyes Vengeance Dragon | `79415624` | [Scripts/c79415624.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c79415624.lua) | 4 |
| Chaos Emperor Dragon - Envoy of the End | `82301904` | [Scripts/c82301904.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c82301904.lua) | 1 |
| Deep-Eyes White Dragon, the Blue Abyss | `67886895` | [Scripts/c67886895.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c67886895.lua) | 1 |
| Abyss Actor - Liberty Dramatist | `65477143` | [Scripts/c65477143.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c65477143.lua) | 1 |
| Sinful Spoils of the Winter Raven's Forest | `42373771` | [Scripts/c42373771.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c42373771.lua) | 4 |
| Silk Bomb Moth | `18300894` | [Scripts/c18300894.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c18300894.lua) | 1 |
| Queen of the Blazing Domain | `72162751` | [Scripts/c72162751.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c72162751.lua) | 1 |
| Snake-Eyes Flamberge Dragon | `48452496` | [Scripts/c48452496.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c48452496.lua) | 4 |
| Mart, Knight of the Winter Raven | `79980427` | [Scripts/c79980427.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c79980427.lua) | 2 |
| Traptrix Pinguicula | `1688285` | [Scripts/c1688285.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c1688285.lua) | 1 |
| Diabellze, Heiress of the Winter Raven's Forest | `63928793` | [Scripts/c63928793.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c63928793.lua) | 3 |
| Angelechy Strategy Score | `13068112` | [Scripts/c13068112.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c13068112.lua) | 1 |
| Sharv Sarga | `75728539` | [Scripts/c75728539.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c75728539.lua) | 1 |
| Junk Warrior/Assault Mode | `23219323` | [Scripts/c23219323.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c23219323.lua) | 1 |
| Hecahands Jauzah | `67021206` | [Scripts/c67021206.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c67021206.lua) | 1 |

:::

## Script Examples

### Goyo Emperor (`59255742`)

Source: [Scripts/c59255742.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c59255742.lua)

```lua
end
function c59255742.ctfilter(c)
	return c:GetControler()~=c:GetOwner()
end
function c59255742.cttg(e,tp,eg,ep,ev,re,r,rp,chk)
```

### Hecahands Tartaros (`57809669`)

Source: [Scripts/c57809669.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c57809669.lua)

```lua
end
function s.ffilter(e,c)
	return c:IsFaceup() and c:GetOwner()==1-e:GetHandlerPlayer()
end
function s.target(e,tp,eg,ep,ev,re,r,rp,chk,chkc)
```

### Radiant Typhoon Varuroon, the Marine Eidolon (`39341885`)

Source: [Scripts/c39341885.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c39341885.lua)

```lua
end
function s.mvfilter(c)
	return c:IsFaceup() and (c:IsControler(c:GetOwner()) or c:IsAbleToChangeControler())
		and not c:IsForbidden() and c:CheckUniqueOnField(c:GetOwner())
end
```
