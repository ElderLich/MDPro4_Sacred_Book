# Group.__add

## Signature

```lua
Group.__add(Group|Card left, Group|Card right) -> Group
```

## Description

Returns a new Group containing cards from both operands, where each operand may be a Card or Group.

## Parameters

- `left` `Group|Card`
- `right` `Group|Card`

## Returns

- `Group` - A new group containing cards from both operands.

## Source

- [`libgroup.cpp:940`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libgroup.cpp#L940)

## Used By

The Standard card-script index contains no direct reference to `Group.__add`.
