# RushDuel.HintOrConfirm

Alias: `RD.HintOrConfirm`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.HintOrConfirm(group, hint_selection, confirm, target_player)
```

## Description

Highlights the selected Group when hint_selection is true. Otherwise, when confirm is true, reveals it to target_player.

### Upstream source comment

```text
显示选择动画, 或者展示卡片组
```


## Source

[`Rush/Utilities/RDFunction.lua:89`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDFunction.lua#L89)

```lua
function RushDuel.HintOrConfirm(group, hint_selection, confirm, target_player)
    if hint_selection then
        Duel.HintSelection(group)
    elseif confirm then
        Duel.ConfirmCards(target_player, group)
    end
end
```

## Used By

The Rush card-script index contains no direct reference to `RushDuel.HintOrConfirm`.
