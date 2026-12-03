# Install and test your first custom card

The [first custom card lesson](../learn/first-custom-card#complete-script)
ends with a Normal Spell that turns a monster face-down and draws one card if
the position change succeeds. This walkthrough puts that Spell in a local
MDPro4 duel.

## Create the database row

Create a project folder called `PracticeSet` with an `Expansions` folder
inside. In DataEditorX, open **Workspace → DataEditor**, choose **File → New**
and create `PracticeSet/Expansions/practice-set.cdb`. Open the new database
when prompted.

| Editor field | Value for this example |
| --- | --- |
| Passcode | `99001234`. This ID is free in the book's December 2026 Standard database. Check your own installed expansions for collisions. |
| Name | Practice Flip |
| Rule | Custom & Illegal |
| Card Type | Spell. Leave the Spell subtypes clear to make a Normal Spell. |
| Effect text | Target 1 face-up monster on the field. Change it to face-down Defense Position, and if you do, draw 1 card. |
| Genre | Position and Draw |

Click **Add Card**. For later edits, select the saved row and click **Modify**.
The category checkboxes make the card searchable. The position change and
draw are implemented in Lua.

## Save the matching script

With Practice Flip selected, enable **Data → Open Lua with CodeEditor** and
click **Open Lua**. Confirm that you want to create the file. Replace the
generated stub with the [complete script](../learn/first-custom-card#complete-script)
and save it. Check that the project contains both files.

```text
PracticeSet/
└── Expansions/
    ├── practice-set.cdb
    └── script/
        └── c99001234.lua
```

In Sacred Book, `Scripts/` is the published Standard script collection.
In an MDPro4 expansion the directory is named **`script`**, singular.
DataEditorX chooses it relative to the open database. Keep the card file
directly in that directory for **Install** to pick it up.

In the script editor, **Tools → Lua Syntax Check** (F5) evaluates the current
text with stand-ins for core objects. For this Spell it loads the function
definitions. The targeting and resolution callbacks run when you activate the
card in a duel.

## Install and find the card

1. Open **Workspace → Project Manager → Custom Project**. Set **MDPro4
   Directory** to the folder containing the game executable and **Custom Project
   Directory** to `PracticeSet`. Both should be existing, separate folders.
2. Check **Resolved Paths**, then click **Install**. The log should show copies
   of `practice-set.cdb` and `c99001234.lua` under the game's `Expansions`
   and `Expansions/script`. **Open .cdb** reopens the project's source copy.
3. If the game is already open, finish any current duel first. **(Re-)start
   MDPro4** closes the running game and launches it again. In game settings,
   set **Duel Engine** to **MDPro4 ocgcore**. This engine runs custom Lua cards
   in offline duels.
4. In the deck editor, clear pool filters that hide custom cards, search for
   **Practice Flip**, and add it to a test deck. Use a local Standard duel that
   accepts the deck.

## Test three game states

| Set up the duel | Expected result | What it checks |
| --- | --- | --- |
| In your Main Phase, have the Spell in hand, a card left to draw, and an ordinary face-up monster that can be set. | You can activate the Spell and select the monster. It turns face-down, then you draw one. | Both the database row and the matching Lua operation loaded. |
| Leave both Monster Zones empty, or leave only face-down monsters. | You cannot activate the Spell. | `Duel.IsExistingTarget` calls the filter during the legality check. |
| Activate on a face-up monster. Chain Book of Moon to that same monster. | Book of Moon resolves first. Practice Flip finds the target already face-down and you draw zero. | The operation checks the target's current state before the draw. |

If the name and text appear but the legal first test gives no prompt, inspect
the installed Lua filename and the two **Install** log entries. If the prompt
appears but the draw is wrong, compare the `Duel.ChangePosition(...) > 0` check
with the [lesson's resolution callback](../learn/first-custom-card#why-resolution-rechecks-everything).

For another iteration, edit the project copy and run **Install** again, or
turn on **Active Sync** after the initial install. Active Sync watches subsequent
file changes. Start a fresh game session to test the installed version.
