# Auxiliary.disfilter1

## Signature

```lua
Auxiliary.disfilter1(Card c) -> bool
```

## Description

Alias for Auxiliary.NegateAnyFilter.
Filter for effects that negate a face-up card. Trap Monsters only need to be face-up, Spell/Trap Cards must be face-up and not already disabled, and monsters use Auxiliary.NegateMonsterFilter.

## Related Functions

- [Auxiliary.NegateAnyFilter](/api/functions/Auxiliary/NegateAnyFilter)
- [Duel.SelectTarget](/api/functions/Duel/SelectTarget)

## Parameters

- `c` `Card`

## Returns

- `bool` - true if c is a valid card to have its effects negated.

## Source

- [`Utilities/utility.lua:765`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Utilities/utility.lua#L765)
- [`Utilities/utility.lua:755`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Utilities/utility.lua#L755)

## Used By

The Standard card-script index contains no direct reference to `Auxiliary.disfilter1`.
