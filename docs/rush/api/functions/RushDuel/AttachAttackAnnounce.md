# RushDuel.AttachAttackAnnounce

Alias: `RD.AttachAttackAnnounce`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.AttachAttackAnnounce(e, card, operation, desc, reset, forced)
```

## Description

Attaches operation to this card's attack declaration as a continuous listener. An optional desc adds a client hint. Returns the listener.

### Upstream source comment

```text
赋予: 攻击宣言时特效
```


## Source

[`Rush/Utilities/RDAttach.lua:110`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDAttach.lua#L110)

```lua
function RushDuel.AttachAttackAnnounce(e, card, operation, desc, reset, forced)
    local e1 = Effect.CreateEffect(e:GetHandler())
    e1:SetType(EFFECT_TYPE_SINGLE + EFFECT_TYPE_CONTINUOUS)
    e1:SetCode(EVENT_ATTACK_ANNOUNCE)
    e1:SetOperation(operation)
    if desc ~= nil then
        e1:SetDescription(desc)
        e1:SetProperty(EFFECT_FLAG_CLIENT_HINT)
    end
    e1:SetReset(reset)
    card:RegisterEffect(e1, forced)
    return e1
end
```

## Used By

The Rush card-script index contains no direct reference to `RushDuel.AttachAttackAnnounce`.
