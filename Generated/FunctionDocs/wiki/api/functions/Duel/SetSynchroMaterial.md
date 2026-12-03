# Duel.SetSynchroMaterial

## Signature

```lua
Duel.SetSynchroMaterial(Group g) -> void
```

## Description

Stores g as the Synchro Material group for the current Synchro Material custom procedure.
Local standard Synchro helpers usually keep their selected material group on the procedure effect instead; this function appears in custom material-provider scripts such as Flower Cardian Synchro helpers.
This records the selected group for the core. It does not move those cards and returns no value.

## Parameters

- `g` `Group` - Selected Synchro Material group to store for the custom procedure.

## Source

- [`libduel.cpp:4995`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L4995)
- [`Define/def.lua:2941`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L2941)
