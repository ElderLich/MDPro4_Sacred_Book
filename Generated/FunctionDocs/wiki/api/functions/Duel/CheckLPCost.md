# Duel.CheckLPCost

## Signature

```lua
Duel.CheckLPCost(int player, int cost, [bool must_pay]) -> bool|nil
```

## Description

Checks whether player can pay the specified LP cost without paying it.
Use this in a Cost callback's chk==0 branch. The core returns false for nonpositive costs, and the optional must_pay flag is passed to the LP-cost check.

## Parameters

- `player` `int` - Player checked for payment ability.
- `cost` `int` - LP amount to check; values of 0 or less return false.
- `must_pay` `bool` optional - Passed through to the core LP-cost check; scripts use true when the player must be able to pay that exact amount.

## Returns

- `bool|nil` - True if the LP cost can be paid; false if it cannot or cost is nonpositive; nil if player is invalid.

## Source

- [`libduel.cpp:4912`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L4912)
- [`Define/def.lua:2346`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L2346)
