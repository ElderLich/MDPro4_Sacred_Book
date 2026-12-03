# Group.__bor

## Signature

```lua
Group.__bor(Group|Card left, Group|Card right) -> Group
```

## Description

Returns a new Group containing cards from both operands; this uses the same core handler as Group.__add.

## Parameters

- `left` `Group|Card`
- `right` `Group|Card`

## Returns

- `Group` - A new group containing cards from both operands.

## Source

- [`libgroup.cpp:941`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libgroup.cpp#L941)

## Used By

The Standard card-script index contains no direct reference to `Group.__bor`.
