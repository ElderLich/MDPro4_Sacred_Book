# Setup

You need three things when learning scripts:

- A script editor.
- A card database (`cards.cdb`) with the card's text and stats.
- A scripts folder containing `c{id}.lua` files.

For this book, the reference data is local to this repository. The generated
examples use `cards.cdb` and `Scripts/` directly. A playable MDPro4 expansion
uses a project CDB in `Expansions/` and card scripts in `Expansions/script/`.
[Install and test your first custom card](../guides/test-a-custom-card) walks
through both files and shows what to expect in a duel.

## File Names

For a card with ID `12345678`, the Standard script path in this book is

```text
Scripts/c12345678.lua
```

The engine loads that script and calls:

```lua
function c12345678.initial_effect(c)
  -- register effects here
end
```

Modern scripts often use `local s,id=GetID()` instead, but the idea is the same:
the script binds code to one card ID.
