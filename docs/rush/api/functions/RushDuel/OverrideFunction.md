# RushDuel.OverrideFunction

Alias: `RD.OverrideFunction`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.OverrideFunction()
```

## Description

Replaces Duel.BreakEffect with an empty function for this Rush environment. A call to Duel.BreakEffect inside a card's operation therefore produces no timing break once the Rush bootstrap has run.

### Upstream source comment

```text
重载函数
```


## Source

[`Rush/Utilities/RDRule.lua:141`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDRule.lua#L141)

```lua
function RushDuel.OverrideFunction()
    -- "那之后" 不打断时点
    Duel.BreakEffect = function()
    end
end
```

## Used By

The Rush library uses this helper inside [`RushDuel.Init`](/rush/api/functions/RushDuel/Init).

```lua
RushDuel.OverrideFunction()
```

[Read the call in RDRule.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDRule.lua#L13)
