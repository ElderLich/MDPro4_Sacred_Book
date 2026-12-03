# Group.__sub

## Signature

```lua
Group.__sub(Group|Card left, Group|Card right) -> Group
```

## Description

Returns a new Group containing cards from the left operand that are not in the right operand.

## Parameters

- `left` `Group|Card`
- `right` `Group|Card`

## Returns

- `Group` - A new group with cards from left that are not in right.

## Source

- [`libgroup.cpp:942`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libgroup.cpp#L942)

## Used By

The Standard card-script index contains no direct reference to `Group.__sub`.
