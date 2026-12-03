# RushDuel.CanSelectGroupAndSet

Alias: `RD.CanSelectGroupAndSet`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.CanSelectGroupAndSet(desc, filter, check, tp, s_range, o_range, min, max, expect, e, break_effect)
```

## Description

Offers an optional Set only if a subgroup satisfies check and fits the available Spell &amp; Trap Zones. Returns the number Set, including zero when declined.

### Upstream source comment

```text
可选操作: 选择魔法, 陷阱卡盖放 (子卡片组)
```


## Source

[`Rush/Utilities/RDAction.lua:212`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDAction.lua#L212)

```lua
function RushDuel.CanSelectGroupAndSet(desc, filter, check, tp, s_range, o_range, min, max, expect, e, break_effect)
    local ct = RushDuel.GetSZoneCount(tp, max)
    if ct >= min then
        return RushDuel._private_action_can_select_group(desc, HINTMSG_SET, filter, check, tp, s_range, o_range, min, ct, expect, false, false, RushDuel._set_spell_trap, e, tp, break_effect)
    end
    return 0
end
```

## Used By

[Explore 2 Rush card scripts referencing `RushDuel.CanSelectGroupAndSet`](/tools/script-explorer?format=rush&mode=code&q=RushDuel.CanSelectGroupAndSet).

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Sparkhearts Girl | `120145014` | [Rush/Scripts/c120145014.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120145014.lua) | 1 |
| Extra Meat the Special Noodle Ninja | `120199038` | [Rush/Scripts/c120199038.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120199038.lua) | 1 |

## Script Examples

### Sparkhearts Girl (`120145014`)

Source: [Rush/Scripts/c120145014.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120145014.lua)

```lua
	RD.SelectAndDoAction(aux.Stringid(m,1),Card.IsFaceup,tp,0,LOCATION_MZONE,1,1,nil,function(g)
		RD.AttachAtkDef(e,g:GetFirst(),-500,0,RESET_EVENT+RESETS_STANDARD+RESET_PHASE+PHASE_END)
		RD.CanSelectGroupAndSet(aux.Stringid(m,2),aux.NecroValleyFilter(cm.setfilter),aux.dncheck,tp,LOCATION_GRAVE,0,1,2,nil,e,true)
	end)
end
```

### Extra Meat the Special Noodle Ninja (`120199038`)

Source: [Rush/Scripts/c120199038.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120199038.lua)

```lua
function cm.operation(e,tp,eg,ep,ev,re,r,rp)
	if Duel.Damage(1-tp,1000,REASON_EFFECT)~=0 and Duel.Draw(tp,1,REASON_EFFECT)~=0 then
		RD.CanSelectGroupAndSet(aux.Stringid(m,2),aux.NecroValleyFilter(cm.setfilter),aux.dncheck,tp,LOCATION_GRAVE,0,1,2,nil,e)
	end
end
```
