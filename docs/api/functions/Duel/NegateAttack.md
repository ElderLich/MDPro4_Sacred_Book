# Duel.NegateAttack

## Signature

```lua
Duel.NegateAttack() -> bool
```

## Description

Attempts to negate the current attack and returns whether the attack was successfully negated.
The core fails if there is no valid current attacker, if the attacker moved or changed field ID, if the attacker cannot attack, if the Damage Step state blocks attack negation, or if the attacker is not affected by the resolving effect.

## Returns

- `bool`

## Source

- [`libduel.cpp:4964`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L4964)
- [`Define/def.lua:2676`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L2676)

## Used By

[Explore 128 Standard card scripts referencing `Duel.NegateAttack`](/tools/script-explorer?format=standard&mode=code&q=Duel.NegateAttack).

::: details Browse 24 matching cards

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Magnet Warrior Sigma Minus | `87814728` | [Scripts/c87814728.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c87814728.lua) | 1 |
| Doodlebook - Uh uh uh! | `94113093` | [Scripts/c94113093.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c94113093.lua) | 1 |
| Smile Action | `47870325` | [Scripts/c47870325.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c47870325.lua) | 1 |
| Magician of Hope | `67865534` | [Scripts/c67865534.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c67865534.lua) | 1 |
| Don Thousand's Throne | `93238626` | [Scripts/c93238626.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c93238626.lua) | 1 |
| Shooting Star Dragon T.G. EX | `63180841` | [Scripts/c63180841.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c63180841.lua) | 1 |
| Performapal Turn Trooper | `220414` | [Scripts/c220414.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c220414.lua) | 1 |
| Destined Duel | `48128081` | [Scripts/c48128081.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c48128081.lua) | 1 |
| Red Nova Dragon/Assault Mode | `82323997` | [Scripts/c82323997.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c82323997.lua) | 1 |
| Parasite Paranoid | `14457896` | [Scripts/c14457896.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c14457896.lua) | 1 |
| Cubic Defense | `4661345` | [Scripts/c4661345.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c4661345.lua) | 1 |
| Performapal Odd-Eyes Butler | `56677752` | [Scripts/c56677752.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c56677752.lua) | 1 |
| Summon Reactor ・SK | `89493368` | [Scripts/c89493368.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c89493368.lua) | 1 |
| Performapal Duelist Extraordinaire | `92644052` | [Scripts/c92644052.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c92644052.lua) | 1 |
| Counter Spell "Negate Attack" | `88421252` | [Scripts/c88421252.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c88421252.lua) | 1 |
| Shooting Star Dragon | `24696097` | [Scripts/c24696097.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c24696097.lua) | 1 |
| Amaze Attraction Viking Vortex | `97182396` | [Scripts/c97182396.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c97182396.lua) | 1 |
| Artmage Varnish -Alteration- | `74011784` | [Scripts/c74011784.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c74011784.lua) | 1 |
| The Door of Destiny | `27062594` | [Scripts/c27062594.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c27062594.lua) | 1 |
| Beetrooper Light Flapper | `88962829` | [Scripts/c88962829.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c88962829.lua) | 1 |
| Marincess Bubble Ring | `19712214` | [Scripts/c19712214.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c19712214.lua) | 1 |
| Cosmic Blazar Dragon | `21123811` | [Scripts/c21123811.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c21123811.lua) | 1 |
| Turn Silence | `5786513` | [Scripts/c5786513.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c5786513.lua) | 1 |
| Legacy of the Duelist | `88851326` | [Scripts/c88851326.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c88851326.lua) | 1 |

:::

## Script Examples

### Magnet Warrior Sigma Minus (`87814728`)

Source: [Scripts/c87814728.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c87814728.lua)

```lua
end
function s.atkop(e,tp,eg,ep,ev,re,r,rp)
	Duel.NegateAttack()
end
```

### Doodlebook - Uh uh uh! (`94113093`)

Source: [Scripts/c94113093.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c94113093.lua)

```lua
end
function c94113093.negop(e,tp,eg,ep,ev,re,r,rp)
	if Duel.NegateAttack() then
		local g=Duel.GetMatchingGroup(aux.NecroValleyFilter(c94113093.spfilter),tp,LOCATION_GRAVE,0,nil,e,tp)
		local ct=Duel.GetLocationCount(tp,LOCATION_MZONE)
```

### Smile Action (`47870325`)

Source: [Scripts/c47870325.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c47870325.lua)

```lua
				if Duel.SendtoGrave(tc,REASON_EFFECT+REASON_DISCARD)~=0 then
					res=true
					Duel.NegateAttack()
				end
			end
```
