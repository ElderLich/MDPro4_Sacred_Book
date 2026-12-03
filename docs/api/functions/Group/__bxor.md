# Group.__bxor

## Signature

```lua
Group.__bxor(Group|Card left, Group|Card right) -> Group
```

## Description

Returns a new Group containing cards present in exactly one operand.

## Parameters

- `left` `Group|Card`
- `right` `Group|Card`

## Returns

- `Group` - A new group containing cards present in exactly one operand.

## Source

- [`libgroup.cpp:944`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libgroup.cpp#L944)

## Used By

The Standard card-script index contains no direct reference to `Group.__bxor`.
