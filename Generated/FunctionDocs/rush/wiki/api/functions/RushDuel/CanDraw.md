# RushDuel.CanDraw

Alias: `RD.CanDraw`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.CanDraw(int desc, int player, int count, [bool break_effect]) -> int
```

## Description

Offers an optional draw during resolution. It checks draw legality, prompts the drawing player, and calls Duel.Draw with REASON_EFFECT if accepted. Use Duel.IsPlayerCanDraw for an activation-stage legality check that must not prompt the player.

## Parameters

- `desc` `int` — Yes/no description ID.
- `player` `int` — Player who answers the prompt and draws.
- `count` `int` — Number of cards to draw.
- `break_effect` `bool` (optional) — If true, calls Duel.BreakEffect after acceptance and before drawing.

## Returns

- `int`: Duel.Draw's count on acceptance, or 0 if the draw is unavailable or declined.

## Example

```lua
-- Heavenly Gift (c120150050.lua) offers two cards if the monsters sent to the GY total at least 10 Levels.
RD.CanDraw(aux.Stringid(m,1),tp,2)
```

## Source

[`Rush/Utilities/RDAction.lua:570`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDAction.lua#L570)

```lua
function RushDuel.CanDraw(desc, player, count, break_effect)
    if Duel.IsPlayerCanDraw(player, count) and Duel.SelectYesNo(player, desc) then
        if break_effect then
            Duel.BreakEffect()
        end
        return Duel.Draw(player, count, REASON_EFFECT)
    end
    return 0
end
```
