# RushDuel.CreateCannotActivateEffect

Alias: `RD.CreateCannotActivateEffect`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.CreateCannotActivateEffect(e, desc, value, player, s_range, o_range, reset)
```

## Description

Blocks activations that satisfy value for the selected players until reset. This wrapper accepts the predicate immediately after desc and returns the registered restriction.

### Upstream source comment

```text
创建限制: 不能把效果发动
```


## Source

[`Rush/Utilities/RDLimit.lua:310`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDLimit.lua#L310)

```lua
function RushDuel.CreateCannotActivateEffect(e, desc, value, player, s_range, o_range, reset)
    return RushDuel.CreateCannotActivateMix(e, desc, player, s_range, o_range, reset, value)
end
```
