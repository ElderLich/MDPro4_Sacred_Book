# Group.GetFirst

## Signature

```lua
Group.GetFirst(Group g) -> Card|nil
```

## Description

Returns the first card in g and resets g's internal iterator to that card. Returns nil when g is empty.

## How To Use It

Use `GetFirst`/`GetNext` to iterate through a Group when helper iterators are not available.

```lua
local tc=g:GetFirst()
while tc do
    -- work with tc
    tc=g:GetNext()
end
```

`GetFirst` resets the Group's internal pointer. Starting a second iteration on the same Group resets that pointer again.

## Parameters

- `g` `Group`

## Returns

- `Card|nil`

## Source

- [`libgroup.cpp:914`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libgroup.cpp#L914)
- [`Define/def.lua:3897`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L3897)
