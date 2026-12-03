# Duel.MSet

## Signature

```lua
Duel.MSet(int player, Card c, bool ignore_count, [Effect|nil e], [int min], [int zone]) -> void
```

## Description

Makes player Set c by a Normal Summon procedure, optionally using effect e and requiring at least min Tributes.
If e is nil, regular Normal Summon/Set rules are used. If ignore_count is true, the once-per-turn Normal Summon limit is ignored.

## Parameters

- `player` `int`
- `c` `Card`
- `ignore_count` `bool`
- `e` `Effect|nil` optional
- `min` `int` optional - default: 0
- `zone` `int` optional - default: 0x1f

## Source

- [`libduel.cpp:4874`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L4874)
- [`Define/def.lua:2037`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L2037)
