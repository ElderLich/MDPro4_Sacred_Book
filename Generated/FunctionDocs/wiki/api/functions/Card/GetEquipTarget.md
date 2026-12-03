# Card.GetEquipTarget

## Signature

```lua
Card.GetEquipTarget(Card c) -> Card|nil
```

## Description

Returns the card that c is currently equipped to, or nil if c has no equip target.
Use this while the Equip Card is still equipped. After it leaves the relationship, use Card.GetPreviousEquipTarget for leave-field triggers.

## How To Use It

Use this while the card is currently equipped and you need the monster it is equipped to.

```lua
local ec=e:GetHandler():GetEquipTarget()
if ec and ec:IsFaceup() then
    -- use the equipped monster
end
```

After the Equip Card leaves the field, this relationship is gone. Use `Card.GetPreviousEquipTarget` in leave-field or sent-to-GY triggers.

## Related Functions

- [Duel.Equip](/api/functions/Duel/Equip)
- [Card.GetPreviousEquipTarget](/api/functions/Card/GetPreviousEquipTarget)
- [Card.GetEquipGroup](/api/functions/Card/GetEquipGroup)

## Parameters

- `c` `Card`

## Returns

- `Card|nil`

## Source

- [`libcard.cpp:3577`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3577)
- [`Define/def.lua:889`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L889)
