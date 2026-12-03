# Auxiliary.XyzLevelFreeTarget

## Signature

```lua
Auxiliary.XyzLevelFreeTarget(function|nil f, function|nil gf, int minct, int maxct, function|nil alterf, int|string|nil alterdesc, function|nil alterop) -> function
```

## Description

Returns the target function for Level-free Xyz Summon procedures; it chooses between alternate material and regular group selection and stores the selected group.

## Parameters

- `f` `function|nil`
- `gf` `function|nil`
- `minct` `int`
- `maxct` `int`
- `alterf` `function|nil`
- `alterdesc` `int|string|nil`
- `alterop` `function|nil`

## Returns

- `function` - Target function for a Level-free Xyz Summon procedure.

## Source

- [`Utilities/procedure.lua:756`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Utilities/procedure.lua#L756)

## Used By

The Standard card-script index contains no direct reference to `Auxiliary.XyzLevelFreeTarget`.
