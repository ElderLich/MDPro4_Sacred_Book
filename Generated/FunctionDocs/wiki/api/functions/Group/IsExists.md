# Group.IsExists

## Signature

```lua
Group.IsExists(Group g, function f, int count, [Card|Group|nil ex], ... any) -> bool
```

## Description

Checks whether at least count cards in g satisfy filter f and are not excluded by ex.
Extra arguments after ex are passed to f after the card argument.

## How To Use It

Use this to check whether a Group contains enough cards with a property.

```lua
if g:IsExists(Card.IsRace,1,nil,RACE_DRAGON) then
    -- at least one Dragon is in g
end
```

The `count` parameter is useful for requirements such as "2 or more monsters with different names" once the filter captures the condition you need.

## Parameters

- `g` `Group`
- `f` `function`
- `count` `int`
- `ex` `Card|Group|nil` optional
- `...` `any`

## Returns

- `bool`

## Source

- [`libgroup.cpp:924`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libgroup.cpp#L924)
- [`Define/def.lua:3986`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L3986)
