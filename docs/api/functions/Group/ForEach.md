# Group.ForEach

## Signature

```lua
Group.ForEach(Group g, function f, ... any) -> void
```

## Description

Editor declaration only in this Standard snapshot. For a runtime loop over a Group, use for tc in aux.Next(g) do ... end.

## How To Use It

The declaration appears in `Define/def.lua`. The shipped Standard helper library supplies `aux.Next(g)` for iteration. War Rock Meteoragon uses `for tc in aux.Next(g) do` and registers a separate 200 ATK increase on each matching monster. [War Rock Meteoragon](https://github.com/Fluorohydride/ygopro-scripts/blob/032545d1b1911be036e1017202eba4fdca112fe7/c10497636.lua)

## Related Functions

- [Auxiliary.Next](/api/functions/Auxiliary/Next)
- [Group.GetFirst](/api/functions/Group/GetFirst)
- [Group.GetNext](/api/functions/Group/GetNext)

## Parameters

- `g` `Group`
- `f` `function`
- `...` `any`

## Source

- [`Define/def.lua:3908`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L3908)

## Used By

The Standard card-script index contains no direct reference to `Group.ForEach`.
