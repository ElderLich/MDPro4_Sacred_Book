# Card.CancelToGrave

## Signature

```lua
Card.CancelToGrave(Card c, [bool cancel]) -> void
```

## Description

Cancels the confirmed-to-Graveyard state for c. If cancel is false, sets that state again.
This state is used for non-continuous Spell/Trap Cards activated on the field before they leave the field; while set, they cannot return to the hand or Deck and are sent to the Graveyard when the Chain ends.
Use this helper to keep such cards on the field, as with Swords of Revealing Light or Scrap-Iron Scarecrow.

## Parameters

- `c` `Card`
- `cancel` `bool` optional - default: true

## Source

- [`libcard.cpp:3709`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3709)
- [`Define/def.lua:1769`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L1769)

## Guided Examples

Learn how to use this function in context:

- [Spell Card Patterns](/learn/spell-card-patterns)
- [Trap Card Patterns](/learn/trap-card-patterns)

## Used By

[Explore 116 Standard card scripts referencing `Card.CancelToGrave`](/tools/script-explorer?format=standard&mode=code&q=Card.CancelToGrave).

::: details Browse 24 matching cards

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| [Salamandra with Chain](/examples/cards/62091148) | `62091148` | [Scripts/c62091148.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c62091148.lua) | 2 |
| [Graydle Split](/examples/cards/75361204) | `75361204` | [Scripts/c75361204.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c75361204.lua) | 2 |
| [Converging Wishes](/examples/cards/20007374) | `20007374` | [Scripts/c20007374.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c20007374.lua) | 2 |
| Number 38: Hope Harbinger Dragon Titanic Galaxy | `63767246` | [Scripts/c63767246.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c63767246.lua) | 1 |
| Scrap-Iron Sacred Statue | `85520170` | [Scripts/c85520170.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c85520170.lua) | 1 |
| Hyper Rank-Up-Magic Ultimate Force | `87818869` | [Scripts/c87818869.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c87818869.lua) | 1 |
| The Phantom Knights' Rank-Up-Magic Launch | `3298689` | [Scripts/c3298689.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c3298689.lua) | 1 |
| Amaze Attraction Wonder Wheel | `93473606` | [Scripts/c93473606.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c93473606.lua) | 2 |
| The Bright Lights of Raise Moon | `9362643` | [Scripts/c9362643.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c9362643.lua) | 1 |
| Shichi-Go-San | `11035075` | [Scripts/c11035075.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c11035075.lua) | 2 |
| Max Metalmorph | `89812483` | [Scripts/c89812483.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c89812483.lua) | 2 |
| Mirror Barrier | `95915457` | [Scripts/c95915457.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c95915457.lua) | 2 |
| Goblin's Crazy Beast | `71100270` | [Scripts/c71100270.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c71100270.lua) | 1 |
| Amaze Attraction Thrill Train | `36591747` | [Scripts/c36591747.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c36591747.lua) | 2 |
| Malefic Force | `68721020` | [Scripts/c68721020.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c68721020.lua) | 2 |
| Red Cocoon | `2542230` | [Scripts/c2542230.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c2542230.lua) | 2 |
| Goblin Biker Grand Pileup | `90946420` | [Scripts/c90946420.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c90946420.lua) | 1 |
| Epurrely Beauty | `98049934` | [Scripts/c98049934.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c98049934.lua) | 1 |
| Limit Code | `86607583` | [Scripts/c86607583.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c86607583.lua) | 2 |
| DoomZ Destruction | `80320877` | [Scripts/c80320877.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c80320877.lua) | 2 |
| Laevatein, Generaider Boss of Shadows | `74615388` | [Scripts/c74615388.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c74615388.lua) | 1 |
| Amaze Attraction Cyclo-Coaster | `66984907` | [Scripts/c66984907.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c66984907.lua) | 2 |
| Gergonne's End | `59490397` | [Scripts/c59490397.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c59490397.lua) | 2 |
| Epurrely Plump | `24434049` | [Scripts/c24434049.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c24434049.lua) | 1 |

:::

## Script Examples

### Salamandra with Chain (`62091148`)

Source: [Scripts/c62091148.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c62091148.lua)

```lua
	if cid~=e:GetLabel() then return end
	if e:GetOwner():IsRelateToChain(ev) then
		e:GetOwner():CancelToGrave(false)
	end
end
```

### Graydle Split (`75361204`)

Source: [Scripts/c75361204.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c75361204.lua)

```lua
	if cid~=e:GetLabel() then return end
	if e:GetOwner():IsRelateToChain(ev) then
		e:GetOwner():CancelToGrave(false)
	end
end
```

### Converging Wishes (`20007374`)

Source: [Scripts/c20007374.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c20007374.lua)

```lua
	if cid~=e:GetLabel() then return end
	if e:GetOwner():IsRelateToChain(ev) then
		e:GetOwner():CancelToGrave(false)
	end
end
```
