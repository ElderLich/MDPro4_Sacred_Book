# Auxiliary.IsCanBeQuickEffect

## Signature

```lua
Auxiliary.IsCanBeQuickEffect(Card c, int tp, int code) -> bool
```

## Description

Checks whether player tp is affected by code, code has a registered quick-effect filter, and that filter accepts c.

## Parameters

- `c` `Card`
- `tp` `int`
- `code` `int`

## Returns

- `bool`

## Source

- [`Utilities/utility.lua:1993`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Utilities/utility.lua#L1993)

## Used By

[Explore 19 Standard card scripts referencing `Auxiliary.IsCanBeQuickEffect`](/tools/script-explorer?format=standard&mode=code&q=Auxiliary.IsCanBeQuickEffect).

::: details Browse 19 matching cards

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Enlilgirsu, the Orcust Mekk-Knight | `74820316` | [Scripts/c74820316.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c74820316.lua) | 4 |
| Ars Magna Elfnote | `23133136` | [Scripts/c23133136.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c23133136.lua) | 2 |
| Chaos Allure Queen | `29925614` | [Scripts/c29925614.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c29925614.lua) | 2 |
| Ars Magna DoomZ | `96749437` | [Scripts/c96749437.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c96749437.lua) | 2 |
| Allure Queen LV5 | `23756165` | [Scripts/c23756165.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c23756165.lua) | 2 |
| Ars Magna Artmage | `60344723` | [Scripts/c60344723.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c60344723.lua) | 2 |
| Ars Magna the Corruption and the Purification | `62368221` | [Scripts/c62368221.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c62368221.lua) | 2 |
| Ars Magna the Finite and the Infinite | `36270527` | [Scripts/c36270527.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c36270527.lua) | 2 |
| Ars Magna the Division and the Union | `99753860` | [Scripts/c99753860.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c99753860.lua) | 2 |
| Galatea-I, the Orcust Automaton | `48835607` | [Scripts/c48835607.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c48835607.lua) | 2 |
| Longirsu, the Orcust Orchestrator | `76145142` | [Scripts/c76145142.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c76145142.lua) | 2 |
| Allure Queen LV3 | `87257460` | [Scripts/c87257460.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c87257460.lua) | 2 |
| Galatea, the Orcust Automaton | `30741503` | [Scripts/c30741503.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c30741503.lua) | 2 |
| Orcustrion | `3134857` | [Scripts/c3134857.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c3134857.lua) | 2 |
| Orcust Knightmare | `4055337` | [Scripts/c4055337.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c4055337.lua) | 2 |
| Allure Queen LV7 | `50140163` | [Scripts/c50140163.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c50140163.lua) | 2 |
| Orcust Cymbal Skeleton | `21441617` | [Scripts/c21441617.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c21441617.lua) | 2 |
| Orcust Brass Bombard | `94046012` | [Scripts/c94046012.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c94046012.lua) | 2 |
| Orcust Harp Horror | `57835716` | [Scripts/c57835716.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c57835716.lua) | 2 |

:::

## Script Examples

### Enlilgirsu, the Orcust Mekk-Knight (`74820316`)

Source: [Scripts/c74820316.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c74820316.lua)

```lua
end
function s.thcon1(e,tp,eg,ep,ev,re,r,rp)
	return not aux.IsCanBeQuickEffect(e:GetHandler(),tp,90351981)
end
function s.thcon2(e,tp,eg,ep,ev,re,r,rp)
```

### Ars Magna Elfnote (`23133136`)

Source: [Scripts/c23133136.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c23133136.lua)

```lua
end
function s.thcon1(e,tp,eg,ep,ev,re,r,rp)
	return not aux.IsCanBeQuickEffect(e:GetHandler(),tp,37279096)
end
function s.thcon2(e,tp,eg,ep,ev,re,r,rp)
```

### Chaos Allure Queen (`29925614`)

Source: [Scripts/c29925614.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c29925614.lua)

```lua
end
function s.eqcon1(e,tp,eg,ep,ev,re,r,rp)
	return not aux.IsCanBeQuickEffect(e:GetHandler(),tp,95937545)
end
function s.eqcon2(e,tp,eg,ep,ev,re,r,rp)
```
