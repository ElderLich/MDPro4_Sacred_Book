# Card.IsOriginalEffectProperty

## Signature

```lua
Card.IsOriginalEffectProperty(Card c, function filter) -> bool
```

## Description

Checks whether c is originally a card with an effect matching filter.

## Parameters

- `c` `Card`
- `filter` `function` - filter(Effect)

## Returns

- `bool`

## Source

- [`libcard.cpp:3565`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3565)
- [`Define/def.lua:827`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L827)

## Used By

[Explore 3 Standard card scripts referencing `Card.IsOriginalEffectProperty`](/tools/script-explorer?format=standard&mode=code&q=Card.IsOriginalEffectProperty).

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Armament Reincarnation | `53770666` | [Scripts/c53770666.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c53770666.lua) | 1 |
| Learning Elf | `32126000` | [Scripts/c32126000.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c32126000.lua) | 1 |
| Liberator Eto | `24643913` | [Scripts/c24643913.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c24643913.lua) | 1 |

## Script Examples

### Armament Reincarnation (`53770666`)

Source: [Scripts/c53770666.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c53770666.lua)

```lua
end
function s.eqfilter(c)
	return c:IsType(TYPE_EQUIP) or c:IsType(TYPE_TRAP) and c:IsOriginalEffectProperty(s.equip_filter)
end
function s.target(e,tp,eg,ep,ev,re,r,rp,chk)
```

### Learning Elf (`32126000`)

Source: [Scripts/c32126000.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c32126000.lua)

```lua
end
function s.ssfilter(c)
	return c:IsType(TYPE_TRAP) and c:IsSSetable() and c:IsOriginalEffectProperty(s.equip_filter)
end
function s.sstg(e,tp,eg,ep,ev,re,r,rp,chk)
```

### Liberator Eto (`24643913`)

Source: [Scripts/c24643913.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c24643913.lua)

```lua
end
function s.cfilter(c)
	return c:IsOriginalEffectProperty(s.quick_filter) and c:GetOriginalType()&TYPE_MONSTER==TYPE_MONSTER and c:IsFaceupEx()
end
function s.spcon(e,c)
```
