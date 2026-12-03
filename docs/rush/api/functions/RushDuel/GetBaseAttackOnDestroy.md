# RushDuel.GetBaseAttackOnDestroy

Alias: `RD.GetBaseAttackOnDestroy`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.GetBaseAttackOnDestroy(c)
```

## Description

Returns Maximum ATK when the card was destroyed in Maximum Mode. Otherwise returns its printed ATK, with a minimum of zero.

### Upstream source comment

```text
获取被破坏时的基础攻击力
```


## Source

[`Rush/Utilities/RDFunction.lua:189`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDFunction.lua#L189)

```lua
function RushDuel.GetBaseAttackOnDestroy(c)
    local atk
    if RushDuel.IsPreviousMaximumMode(c) and c:IsReason(REASON_DESTROY) then
        atk = c.maximum_attack
    else
        atk = c:GetTextAttack()
    end
    return math.max(0, atk)
end
```

## Used By

[Explore 3 Rush card scripts referencing `RushDuel.GetBaseAttackOnDestroy`](/tools/script-explorer?format=rush&mode=code&q=RushDuel.GetBaseAttackOnDestroy).

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Elemental HERO Shining Flare Wingman | `120264000` | [Rush/Scripts/c120264000.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120264000.lua) | 1 |
| Evil HERO Inferno Wing | `120311022` | [Rush/Scripts/c120311022.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120311022.lua) | 1 |
| Elemental HERO Flame Wingman | `120263001` | [Rush/Scripts/c120263001.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120263001.lua) | 1 |

## Script Examples

### Elemental HERO Shining Flare Wingman (`120264000`)

Source: [Rush/Scripts/c120264000.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120264000.lua)

```lua
function cm.damop(e,tp,eg,ep,ev,re,r,rp,tc)
	if tc then
		local dam=RD.GetBaseAttackOnDestroy(tc)
		Duel.Hint(HINT_CARD,0,m)
		Duel.Damage(1-tp,dam,REASON_EFFECT)
```

### Evil HERO Inferno Wing (`120311022`)

Source: [Rush/Scripts/c120311022.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120311022.lua)

```lua
function cm.damop(e,tp,eg,ep,ev,re,r,rp,tc)
	if tc then
		local atk=RD.GetBaseAttackOnDestroy(tc)
		local def=RD.GetBaseDefenseOnDestroy(tc)
		local dam=math.max(atk,def)
```

### Elemental HERO Flame Wingman (`120263001`)

Source: [Rush/Scripts/c120263001.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120263001.lua)

```lua
function cm.damop(e,tp,eg,ep,ev,re,r,rp,tc)
	if tc then
		local dam=RD.GetBaseAttackOnDestroy(tc)
		Duel.Hint(HINT_CARD,0,m)
		Duel.Damage(1-tp,dam,REASON_EFFECT)
```
