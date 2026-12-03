---
title: Changelog
description: Recent changes to the YGOPro core, Standard and Rush Duel scripts, and MDPro4 card databases, with examples for card authors.
pageClass: changelog-page
---

# Changelog

## December 3, 2026

This refresh brings in opponent-chosen Special Summon zones, a shared way to require Synchro Materials, and a Rush Ritual helper for effects that have already chosen their material.

<div class="changelog-catalogs">
  <a href="./tools/card-explorer?format=standard&amp;lang=en-US">
    <strong>15,250</strong>
    <span>Standard cards in English</span>
    <small>144 new scripts · 268 revised</small>
  </a>
  <a href="./tools/card-explorer?format=rush&amp;lang=en-US">
    <strong>4,264</strong>
    <span>Rush cards in English</span>
    <small>123 new scripts · 42 revised</small>
  </a>
</div>

The totals come from the English `cards.cdb` and `rush_cards.cdb`. Card Explorer includes alternate artworks and cards that share another card's script. [English database snapshot](https://github.com/ElderLich/MDPro4_Data/tree/0b61725326bd33fcee09e198449fdd1aba0ef8d4/Data/locales/en-US)

### Who chooses the zone?

The new Field Spell **Angelechy Endgame Problem** lets you choose where your opponent Special Summons once you have two face-up “Angelechy” Monster Cards in your Spell & Trap Zone. Its Lua script registers a player effect on the Field Spell.

```lua
e3:SetCode(EFFECT_OPPO_SELECT_SPSUMMON_ZONE)
e3:SetProperty(EFFECT_FLAG_PLAYER_TARGET)
e3:SetRange(LOCATION_FZONE)
e3:SetCondition(s.seqcon)
e3:SetTargetRange(0,1)
```

`s.seqcon` checks the two-card threshold. With the player-target property, `SetTargetRange(0,1)` applies the effect to the opponent. When that player Special Summons, the core's `operations.cpp` gives **you** the choice of legal zones for their summon. `constant.lua` supplies the effect name used by the script. [Angelechy Endgame Problem's script](./tools/script-explorer?q=12845564) · [Core change](https://github.com/Fluorohydride/ygopro-core/commit/20d1c9687ca796c683f91b9dbd0b88dc807d1454) · [Lua constant](https://github.com/Fluorohydride/ygopro-scripts/commit/7aaa8907725f9b552d49333128db20033487e206)

Position changes also became more precise. An `EFFECT_CANNOT_CHANGE_POS_E` value can forbid individual destination positions. `card.cpp` collects those restrictions, and `operations.cpp` checks the requested position before moving the monster. An effect trying to turn a Token face-down now leaves its position unchanged. [Position restrictions](https://github.com/Fluorohydride/ygopro-core/commit/7bd9ef6ddb0983e91c13d93273b6a1eb0dda71ca) · [Token fix](https://github.com/Fluorohydride/ygopro-core/commit/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981)

### Standard scripts

**Card-type hints in the editor.** The October core added card-type methods. The Lua declarations in `def.lua` now describe `Card.GetCardType`, `Card.IsCardType`, and `Card.IsAllCardTypes`, including the difference between matching any bit and matching every bit in a type mask. [Card-type examples](./learn/engine-updates#card-type-and-current-type) · [Declaration change](https://github.com/mercury233/ygopro-scripts-define/commit/0dbf45933593d716ed5c4093977d90ae6047d391)

**Requiring a specific Synchro Material.** Repair Genex Controller restricts its player's Extra Deck summons for the rest of the turn to Synchro Summons using a Genex Tuner. Its updated script registers the restriction when its Normal Summon effect resolves.

```lua
aux.RegisterSynchroMaterialRequire(
    c,tp,s.tlmfilter,RESET_PHASE+PHASE_END
)
```

`c` supplies the effect source and `tp` identifies the restricted player. The card's `s.tlmfilter` checks for both the Genex set code and the Tuner type. In `procedure.lua`, Synchro procedures check proposed materials against that filter. The final argument expires the restriction at the End Phase. [Helper reference](./api/functions/Auxiliary/RegisterSynchroMaterialRequire) · [Repair Genex Controller's script](./tools/script-explorer?q=8173184) · [Procedure change](https://github.com/Fluorohydride/ygopro-scripts/commit/af18472765c5d7b8824c30cfdcf52e17269efa94)

**Marking a Special Summon from the Deck.** Shell Knight can add a Level 8 Rock to the hand or Special Summon it from the Deck if Fossil Fusion is in the Graveyard. Its effect now includes `CATEGORY_DECK_SPSUMMON` alongside `CATEGORY_SPECIAL_SUMMON`. Use the new category in `SetCategory` to describe that possibility. The card's operation still performs the summon. [Shell Knight's script](./tools/script-explorer?q=10163855) · [Category and card changes](https://github.com/Fluorohydride/ygopro-scripts/commit/3eb2ee8601fa668bbf6907b6c64d56e85b374ff6)

### Rush Duel scripts

**Using a monster the effect already chose.** The new Rush Spell **Lena's Mushroom Soup** makes a face-up monster lose 700 ATK. If you chose your own “Doomed by the Blackblight”, you can use that very monster as Ritual Material.

```lua
if tc:IsControler(tp) and tc:IsCode(list[1]) then
    RD.CanRitualSummonWithMaterial(
        aux.Stringid(m,2),RITUAL_ORIGINAL_LEVEL_GREATER,
        tc,cm.spfilter,RD.RitualToGrave,e,tp,POS_FACEUP,true
    )
end
```

`tc` is the monster whose ATK just changed. The new helper in `RDRitual.lua` asks whether to summon, then uses `cm.spfilter` to offer eligible Level 1 DARK Warrior Ritual Monsters. `RD.RitualToGrave` sends the supplied material to the Graveyard and `POS_FACEUP` sets the allowed summon positions. The original material selection carries through to the summon. [Helper reference](./rush/api/functions/RushDuel/CanRitualSummonWithMaterial) · [Read the Rush card script](./tools/script-explorer?format=rush&q=120310055) · [Ritual helper change](https://git.moenext.com/mycard/ygopro-rush-duel/-/commit/93dea56e99e412cca48b513c1719291aa8089de4)

**Keeping a Maximum Monster's pieces together.** `RDMaximum.lua` handles what happens to the left and right pieces when the center leaves the field in Maximum Mode. When a battle effect sends the destroyed Maximum Monster to the bottom of the Deck, the helper now sends all three pieces there and lets them be ordered. [Maximum procedure change](https://git.moenext.com/mycard/ygopro-rush-duel/-/commit/686a95a850ebe5f75508e1f9da15490b5342eed2)

### Card authoring and reference updates

The [custom-card walkthrough](./guides/test-a-custom-card) takes Practice Flip
from its database row to a duel. Try it once against a face-up monster, then
chain Book of Moon. The draw depends on Practice Flip turning its target
face-down during resolution.

The [zone-count guide](./learn/field-zones-and-sequences) now shows how to turn
the second return from a zone-count call into a placement mask. In Rush Duel,
[`RD.CanDraw`](./rush/api/functions/RushDuel/CanDraw) can prompt the player
and perform the draw. Its page includes a card example for using it during
resolution. The [Rush reference](./rush/api/) also explains the helpers used
inside costs and summon procedures.

**Finding a script to learn from.** The
[homepage](./) follows Pot of Greed from “Draw 2 cards” to the engine call.
Function pages now distinguish a card reading its own passcode from an effect
reading its effect code. Compare the examples for
[`Card.GetCode`](./api/functions/Card/GetCode) and
[`Effect.GetCode`](./api/functions/Effect/GetCode).
When a Rush helper is called inside the library, its page links to the caller.
For example, [`RD.RitualOperation`](./rush/api/functions/RushDuel/RitualOperation#used-by)
shows where the Ritual procedure installs its resolution callback.

## October 14, 2026

Card Explorer gained Standard and Rush catalogs in 11 languages. You can search card text, inspect alternate artwork entries, and look up cards without a standalone Lua script. [Open Card Explorer](./tools/card-explorer) · [Catalog update](https://github.com/ElderLich/MDPro4_Sacred_Book/commit/5f5f6c51640b851b2fe3dafc4728975293a30998)

## October 11, 2026

The shared core gained calls for checking a card's type after card-type changes, including its previous card type on the field. The October lesson uses card examples to show when to call `IsCardType`, `IsAllCardTypes`, and `IsType`. This refresh also introduced a separate Rush helper reference. [October engine lesson](./learn/engine-updates) · [Rush helper reference](./rush/api/functions/)
