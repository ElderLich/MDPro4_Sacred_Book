# Group.GetNext

## Signature

```lua
Group.GetNext(Group g) -> Card|nil
```

## Description

Advances g's internal iterator and returns the next card, or nil when there are no more cards.

## How To Use It

`GetNext` belongs to the `GetFirst` iteration pattern. It advances the same internal pointer and returns nil after the final card.

```lua
for tc in aux.Next(g) do
    -- aux.Next wraps GetFirst/GetNext
end
```

When you only need the number of cards, use `#g` or `g:GetCount()` instead of iterating.

## Parameters

- `g` `Group`

## Returns

- `Card|nil`

## Source

- [`libgroup.cpp:913`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libgroup.cpp#L913)
- [`Define/def.lua:3891`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L3891)
