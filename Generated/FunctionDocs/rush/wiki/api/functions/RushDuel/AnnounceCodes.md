# RushDuel.AnnounceCodes

Alias: `RD.AnnounceCodes`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.AnnounceCodes(player, codes)
```

## Description

Prompts player to announce one card from the array of allowed codes and returns the announced code. An empty array yields nil.

### Upstream source comment

```text
让玩家从多个卡名中宣言一个
```


## Source

[`Rush/Utilities/RDFunction.lua:210`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDFunction.lua#L210)

```lua
function RushDuel.AnnounceCodes(player, codes)
    if #codes == 0 then
        return nil
    end
    local afilter = {codes[1], OPCODE_ISCODE}
    if #codes > 1 then
        for i = 2, #codes do
            table.insert(afilter, codes[i])
            table.insert(afilter, OPCODE_ISCODE)
            table.insert(afilter, OPCODE_OR)
        end
    end
    Duel.Hint(HINT_SELECTMSG, player, HINTMSG_CODE)
    return Duel.AnnounceCard(player, table.unpack(afilter))
end
```
