# RushDuel.IsOperatedGroupExists

Alias: `RD.IsOperatedGroupExists`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.IsOperatedGroupExists([function filter], [int count], [Card|Group|nil expect]) -> bool
```

## Description

Tests the Group from the most recent core operation. Read it immediately after that operation. Pass a location check in filter when the outcome depends on where a card ended up.

## Parameters

- `filter` `function` (optional) — Predicate tested on each operated Card. Omit it to skip the check entirely.
- `count` `int` (optional) — Minimum required matches when a predicate is supplied.
- `expect` `Card|Group|nil` (optional) — Cards excluded from the matches.

## Returns

- `bool`: True if filter is nil, otherwise the result of Group.IsExists.

## Example

```lua
-- Sevens Road Witch (c120115001.lua) checks its Special Summon result first,
-- then checks that the operated Group contains its named monster.
local summoned_named_card=RD.IsOperatedGroupExists(cm.exfilter,1,nil)
```

## Source

[`Rush/Utilities/RDCondition.lua:426`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCondition.lua#L426)

```lua
function RushDuel.IsOperatedGroupExists(filter, count, expect)
    return filter == nil or Duel.GetOperatedGroup():IsExists(filter, count, expect)
end
```

## Used By

[Explore 17 Rush card scripts referencing `RushDuel.IsOperatedGroupExists`](/tools/script-explorer?format=rush&mode=code&q=RushDuel.IsOperatedGroupExists).

::: details Browse 17 matching cards

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| [Abyssal Dragon Lord Abyss Poseidra \[L\]](/examples/rush-cards/120239013) | `120239013` | [Rush/Scripts/c120239013.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120239013.lua) | 1 |
| [Star Protector Recapture](/examples/rush-cards/120306063) | `120306063` | [Rush/Scripts/c120306063.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120306063.lua) | 1 |
| [Curse of the Magiclad Dragon](/examples/rush-cards/120304061) | `120304061` | [Rush/Scripts/c120304061.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120304061.lua) | 1 |
| Celeb Rose Warlock | `120254046` | [Rush/Scripts/c120254046.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120254046.lua) | 1 |
| Machine Inspector | `120257057` | [Rush/Scripts/c120257057.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120257057.lua) | 1 |
| Constructor Sentry Dragline | `120247042` | [Rush/Scripts/c120247042.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120247042.lua) | 1 |
| Celeb Rose Enchanter | `120254050` | [Rush/Scripts/c120254050.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120254050.lua) | 1 |
| Sevens Road Witch | `120115001` | [Rush/Scripts/c120115001.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120115001.lua) | 1 |
| Frenzied Panda of the Bamboo Forest | `120294028` | [Rush/Scripts/c120294028.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120294028.lua) | 1 |
| Spice the Special Noodle Ninja Rich Broth | `120300036` | [Rush/Scripts/c120300036.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120300036.lua) | 1 |
| Specter of Heaven's Beginning | `120249035` | [Rush/Scripts/c120249035.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120249035.lua) | 1 |
| Cat Claw Girl | `120235016` | [Rush/Scripts/c120235016.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120235016.lua) | 1 |
| Draconic Fruits | `120294046` | [Rush/Scripts/c120294046.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120294046.lua) | 1 |
| Shield in the Right Hand | `120246048` | [Rush/Scripts/c120246048.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120246048.lua) | 1 |
| Descent of the Sweeping Spirit | `120228057` | [Rush/Scripts/c120228057.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120228057.lua) | 1 |
| Volcano Black Dragon | `120283041` | [Rush/Scripts/c120283041.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120283041.lua) | 1 |
| Space Resonance | `120260019` | [Rush/Scripts/c120260019.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120260019.lua) | 1 |

:::

## Script Examples

### Abyssal Dragon Lord Abyss Poseidra [L] (`120239013`)

Source: [Rush/Scripts/c120239013.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120239013.lua)

```lua
	if chk==0 then return g:GetCount()>0 end
	RD.SendToDeckBottom(g,e,tp,REASON_COST)
	if RD.IsOperatedGroupExists(cm.exfilter,3,nil) then
		e:SetValue(1)
	else
```

### Star Protector Recapture (`120306063`)

Source: [Rush/Scripts/c120306063.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120306063.lua)

```lua
	RD.SelectAndDoAction(HINTMSG_DESTROY,nil,tp,0,LOCATION_ONFIELD,1,1,nil,function(g)
		if Duel.Destroy(g,REASON_EFFECT)~=0
			and RD.IsOperatedGroupExists(cm.exfilter,1,nil)
			and RD.CanSelectAndSpecialSummon(aux.Stringid(m,1),aux.NecroValleyFilter(cm.spfilter),tp,LOCATION_GRAVE,0,1,1,nil,e,POS_FACEUP)~=0 then
			local tc=Duel.GetOperatedGroup():GetFirst()
```

### Curse of the Magiclad Dragon (`120304061`)

Source: [Rush/Scripts/c120304061.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120304061.lua)

```lua
		if Duel.SendtoGrave(g,REASON_EFFECT)~=0 then
			if RD.CanSelectAndSpecialSummon(aux.Stringid(m,1),aux.NecroValleyFilter(cm.spfilter),tp,LOCATION_GRAVE,0,1,2,nil,e,POS_FACEUP_DEFENSE,true)~=0
				and RD.IsOperatedGroupExists(cm.exfilter,1,nil) then
				local filter=RD.Filter(cm.posfilter,e,tp)
				RD.CanSelectAndDoAction(aux.Stringid(m,2),HINTMSG_SET,filter,tp,0,LOCATION_MZONE,1,1,nil,function(sg)
```
