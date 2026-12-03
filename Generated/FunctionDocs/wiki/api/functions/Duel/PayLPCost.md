# Duel.PayLPCost

## Signature

```lua
Duel.PayLPCost(int player, int cost, [bool must_pay]) -> void
```

## Description

Makes player pay the specified LP cost.
Call this only in the real Cost branch after the chk==0 branch has used Duel.CheckLPCost or an equivalent legality check.

## Parameters

- `player` `int` - Player who pays the LP cost.
- `cost` `int` - LP amount to pay.
- `must_pay` `bool` optional - Passed through to the core LP-cost payment processor.

## Source

- [`libduel.cpp:4913`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L4913)
- [`Define/def.lua:2352`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L2352)
