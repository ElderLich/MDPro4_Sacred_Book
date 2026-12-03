# Card.GetTextAttack

## Signature

```lua
Card.GetTextAttack(Card c) -> int
```

## Description

Returns the ATK value recorded in c's card data.
This is the printed/database value, not the current ATK. Unlike Card.GetAttack, the binding does not clamp unknown ATK to 0, except cards marked STATUS_NO_LEVEL return 0.

## Parameters

- `c` `Card`

## Returns

- `int`

## Source

- [`libcard.cpp:3496`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3496)
- [`Define/def.lua:413`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L413)

## Used By

[Explore 117 Standard card scripts referencing `Card.GetTextAttack`](/tools/script-explorer?format=standard&mode=code&q=Card.GetTextAttack).

::: details Browse 24 matching cards

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| [Stratiae the Stratasmasher Dino](/examples/cards/3841104) | `3841104` | [Scripts/c3841104.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c3841104.lua) | 1 |
| Duel Link Dragon, the Duel Dragon | `60025883` | [Scripts/c60025883.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c60025883.lua) | 1 |
| Abyss Vagrada the Abyssal Cubic Lord | `28395288` | [Scripts/c28395288.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c28395288.lua) | 1 |
| Divine Anima Infinity the Omnific Cubic Supreme Lord | `5383983` | [Scripts/c5383983.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c5383983.lua) | 1 |
| Meklord Astro Mekanikle | `63468625` | [Scripts/c63468625.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c63468625.lua) | 2 |
| King of Beasts, Risen from the Valley of Flames | `59128241` | [Scripts/c59128241.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c59128241.lua) | 1 |
| Spirit Poacher | `85150300` | [Scripts/c85150300.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c85150300.lua) | 1 |
| The Winged Dragon of Ra, Sun God of Darkness | `10000100` | [Scripts/c10000100.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c10000100.lua) | 1 |
| Raidraptor - Rising Rebellion Falcon | `71222868` | [Scripts/c71222868.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c71222868.lua) | 2 |
| Tragic Twin Twined Jewels | `81143465` | [Scripts/c81143465.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c81143465.lua) | 2 |
| Crossmind Archfiend | `52644170` | [Scripts/c52644170.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c52644170.lua) | 2 |
| Cynet Backdoor | `43839002` | [Scripts/c43839002.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c43839002.lua) | 4 |
| CXyz Gimmick Puppet Fanatix Machinix | `3685372` | [Scripts/c3685372.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c3685372.lua) | 2 |
| Blaze Cannon | `4059313` | [Scripts/c4059313.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c4059313.lua) | 2 |
| Maiden of Blue Tears | `99176254` | [Scripts/c99176254.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c99176254.lua) | 2 |
| Allure Queen LV5 | `23756165` | [Scripts/c23756165.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c23756165.lua) | 1 |
| Meklord Astro Dragon Triskelion | `4837861` | [Scripts/c4837861.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c4837861.lua) | 1 |
| Super Armored Robot Armed Black Iron "C" | `77754169` | [Scripts/c77754169.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c77754169.lua) | 2 |
| Zenet Per Aarkh | `72278590` | [Scripts/c72278590.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c72278590.lua) | 1 |
| Attribute Rejection | `87465873` | [Scripts/c87465873.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c87465873.lua) | 2 |
| Ebon Sun | `96029570` | [Scripts/c96029570.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c96029570.lua) | 1 |
| Crystal Clear Wing Synchro Dragon | `59765225` | [Scripts/c59765225.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c59765225.lua) | 1 |
| Meklord Emperor Granel | `4545683` | [Scripts/c4545683.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c4545683.lua) | 1 |
| Meklord Emperor Skiel | `31930787` | [Scripts/c31930787.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c31930787.lua) | 1 |

:::

## Script Examples

### Stratiae the Stratasmasher Dino (`3841104`)

Source: [Scripts/c3841104.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c3841104.lua)

```lua
	for tc in aux.Next(g) do
		if tc:IsLinkRace(RACE_DINOSAUR) and aux.covcheck(tc) then
			local tatk=tc:GetTextAttack()
			if tatk>0 then atk=atk+tatk end
		end
```

### Duel Link Dragon, the Duel Dragon (`60025883`)

Source: [Scripts/c60025883.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c60025883.lua)

```lua
	local zone=bit.band(c:GetLinkedZone(tp),0x1f)
	local tc=e:GetLabelObject()
	local atk=tc:GetTextAttack()
	local def=tc:GetTextDefense()
	local lv=tc:GetOriginalLevel()
```

### Abyss Vagrada the Abyssal Cubic Lord (`28395288`)

Source: [Scripts/c28395288.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c28395288.lua)

```lua
	local catk=e:GetHandler():GetAttack()
	local tc=te:GetHandler()
	local atk=tc:GetTextAttack()
	local ct=Duel.GetCurrentChain()
	for ev=1,ct do
```
