# Auxiliary.GetSynMaterials

## Signature

```lua
Auxiliary.GetSynMaterials(int tp, Card syncard) -> Group
```

## Description

Returns the available Synchro Materials for tp and syncard, including valid hand materials when any field material enables hand Synchro use.

## Parameters

- `tp` `int`
- `syncard` `Card`

## Returns

- `Group` - Available Synchro Materials.

## Source

- [`Utilities/procedure.lua:173`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Utilities/procedure.lua#L173)

## Used By

The Standard card-script index contains no direct reference to `Auxiliary.GetSynMaterials`.
