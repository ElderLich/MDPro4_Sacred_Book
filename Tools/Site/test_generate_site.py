import unittest
import json
import sqlite3
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from Tools.Site import generate_site as site
from Tools.Site.generate_site import extract_script_constants
from Tools.Site.validate_markdown_links import markdown_links, validate_root


class MarkdownLinkTests(unittest.TestCase):
    def test_multiline_links_are_checked_with_their_opening_line(self) -> None:
        with TemporaryDirectory() as directory:
            root = Path(directory)
            page = root / "index.md"
            page.write_text("# Links\n\n[Missing card\nexample](missing)\n\n"
                            "<a\n href=\"valid\">Valid</a>\n\n"
                            "```md\n[Ignored\nexample](code-only)\n```\n", encoding="utf-8")
            (root / "valid.md").write_text("# Valid\n", encoding="utf-8")
            self.assertEqual(markdown_links(page), [(3, "missing"), (6, "valid")])
            problems = validate_root(root)
            self.assertEqual(len(problems), 1)
            self.assertIn("index.md:3: missing target missing", problems[0])


class ScriptExplorerIndexTests(unittest.TestCase):
    def test_published_example_urls_survive_new_rankings(self) -> None:
        with TemporaryDirectory() as directory:
            docs = Path(directory)
            (docs / "learn").mkdir()
            (docs / "learn/lesson.md").write_text("[Card](/examples/cards/23)", encoding="utf-8")
            data = docs / "public/data"
            (data / "rush").mkdir(parents=True)
            (data / "featured-card-ids.json").write_text("[11]", encoding="utf-8")
            with patch.object(site, "DOCS_DIR", docs):
                self.assertEqual(site.linked_example_ids(), {11, 23})
                self.assertEqual(site.linked_example_ids("rush"), set())
                (data / "rush/featured-card-ids.json").write_text("[42]", encoding="utf-8")
                self.assertEqual(site.linked_example_ids("rush"), {42})

    def test_database_categories_are_not_lua_effect_categories(self) -> None:
        # Pot of Greed's DB category is 0x100; Lua CATEGORY_DRAW is 0x10000.
        self.assertEqual(site.category_labels_from_mask(0x100), ['Draw'])
        # Mystic Dealer carries Draw and Type-Related database search flags.
        self.assertEqual(site.category_labels_from_mask(1048832), ['Draw', 'Type-Related'])
        self.assertEqual(site.category_labels_from_mask(-2147483648), ['Negate Effect'])
        self.assertEqual(site.category_labels_from_mask(0x800000000), ['Hand Trap'])

    def test_extracts_named_constants_without_comment_only_matches(self) -> None:
        script = """
        e1:SetType(EFFECT_TYPE_FIELD+EFFECT_TYPE_CONTINUOUS)
        e1:SetCode(EVENT_ADJUST)
        e1:SetRange(LOCATION_MZONE)
        e1:SetCode(EVENT_ADJUST)
        -- e2:SetCode(EVENT_FREE_CHAIN)
        """

        self.assertEqual(
            extract_script_constants(site.lua_code(script)),
            [
                "EFFECT_TYPE_CONTINUOUS",
                "EFFECT_TYPE_FIELD",
                "EVENT_ADJUST",
                "LOCATION_MZONE",
            ],
        )

    def test_global_calls_and_callbacks_exclude_comments_and_string_literals(self) -> None:
        script = """-- GetID()
local tip = [=[ GetID() Duel.Draw(1,2,3) ]=]
--[==[ RD.Draw CARD_IGNORE ]==]
local caption = "Duel.Draw -- fake"
local s,id=GetID()
local f=Card.IsFaceup
"""
        names = {"GetID", "Duel.Draw", "Card.IsFaceup", "RushDuel.Draw"}
        code = site.lua_code(script)
        self.assertEqual(site.extract_api_calls(code, names, {}), ["Card.IsFaceup", "GetID"])
        self.assertEqual(site.extract_script_constants(code), [])
        self.assertEqual(site.count_api_calls(code, "GetID"), 1)
        self.assertIn("local s,id=GetID()", site.extract_call_snippet(script, "GetID"))

    def test_rush_alias_calls_link_to_canonical_reference(self) -> None:
        names = {"RushDuel.AddEffect", "Duel.Draw"}
        script = "RD.AddEffect(c)\nDuel.Draw(tp,1,REASON_EFFECT)"
        self.assertEqual(site.extract_api_calls(script, names, {}), ["Duel.Draw", "RushDuel.AddEffect"])
        self.assertEqual(site.count_api_calls(script, "RushDuel.AddEffect"), 1)
        self.assertIn("RD.AddEffect", site.extract_call_snippet(script, "RushDuel.AddEffect"))

    def test_shared_method_names_use_receiver_evidence_for_counts_and_snippets(self) -> None:
        methods = {
            "Clone": ["Group.Clone", "Effect.Clone"], "GetCode": ["Effect.GetCode", "Card.GetCode"],
            "GetType": ["Effect.GetType", "Card.GetType"], "GetFieldID": ["Effect.GetFieldID", "Card.GetFieldID"],
            "GetOwner": ["Effect.GetOwner", "Card.GetOwner"], "IsFaceup": ["Card.IsFaceup"],
        }
        names = {name for owners in methods.values() for name in owners}
        script = """function s.initial_effect(card)
    card:GetCode()
    local original = Effect.CreateEffect(card)
    local copy = original:Clone()
    original:GetFieldID()
end
function s.filter(candidate)
    return candidate:IsFaceup() and candidate:GetCode() == 1
end
function s.operation(other)
    other:GetCode()
    local pool = Group.CreateGroup()
    local copied = pool:Clone()
    local card = pool:GetFirst()
    card:GetOwner()
    if other:GetType() & EFFECT_TYPE_TRIGGER_O ~= 0 then return end
    pool:GetFirst():GetType()
    local get = Effect.GetCode
end
"""
        refs = site.shared_method_lines(script, methods)
        self.assertEqual(refs["Card.GetCode"], [1, 7])
        self.assertEqual(refs["Effect.GetCode"], [17])
        self.assertEqual(refs["GetCode"], [10])
        self.assertEqual(refs["Group.Clone"], [12])
        self.assertEqual(refs["Effect.Clone"], [3])
        self.assertEqual(refs["Effect.GetType"], [15])
        self.assertEqual(refs["Card.GetType"], [16])
        self.assertEqual(refs["Effect.GetFieldID"], [4])
        self.assertEqual(refs["Card.GetOwner"], [14])
        self.assertNotIn("Effect.GetOwner", site.extract_api_calls(script, names, methods, refs))
        self.assertEqual(site.count_api_calls(script, "Effect.GetCode", refs), 1)
        sample = site.extract_call_snippet(script, "Effect.GetCode", script, refs)
        self.assertIn("local get = Effect.GetCode", sample)
        self.assertNotIn("candidate:GetCode()", sample)

    def test_unknown_reassigned_and_shadowed_receivers_stay_unqualified(self) -> None:
        methods = {"Clone": ["Group.Clone", "Effect.Clone"]}
        script = """function s.foo()
    local x=Effect.CreateEffect(c)
    x = arbitrary()
    x:Clone()
    game.x:Clone()
    factory():Clone()
end
function s.bar(x)
    x:Clone()
end
"""
        refs = site.shared_method_lines(script, methods)
        self.assertEqual(refs["Clone"], [3, 4, 5, 8])
        self.assertEqual(refs["Effect.Clone"], [])
        self.assertEqual(refs["Group.Clone"], [])
        self.assertEqual(site.extract_api_calls(script, set(methods["Clone"]), methods, refs), [])

    def test_rush_callers_only_include_callbacks_inside_active_definitions(self) -> None:
        with TemporaryDirectory() as directory:
            root = Path(directory)
            path = "RDRitual.lua"
            (root / path).write_text(
                "function RushDuel.CreateRitualEffect()\n    return RD.OldCallback()\nend\n"
                "function RushDuel.CreateRitualEffect()\n"
                "    if extra then\n        run(function() return true end)\nend\n"
                '    note="RD.OldCallback" -- RD.OldCallback()\n'
                "    e:SetOperation(RD.RitualOperation)\nend\nRD.OldCallback()\n",
                encoding="utf-8")
            functions = [
                {"name": f"RushDuel.{name}", "source_files": [{"path": source, "line": line}]}
                for name, source, line in (
                    ("CreateRitualEffect", path, 4), ("RitualOperation", "Other.lua", 1),
                    ("OldCallback", "Other.lua", 2))
            ]
            with patch.object(site, "WORKSPACE", root):
                refs = site.rush_helper_callers({"functions": functions, "metadata": {"source_files": [path]}})
            self.assertEqual(refs, {"RushDuel.RitualOperation": {
                "RushDuel.CreateRitualEffect": (path, 9, "e:SetOperation(RD.RitualOperation)")}})
            self.assertEqual(site.api_link("RushDuel.RitualOperation"), "/rush/api/functions/RushDuel/RitualOperation")

    def test_standard_and_rush_keep_same_passcode_separate(self) -> None:
        with TemporaryDirectory() as directory:
            root = Path(directory)
            generated = root / "Generated"
            (generated / "rush").mkdir(parents=True)
            for relative, names in (("api_functions.generated.json", ["Duel.Draw"]), ("rush/api_functions.generated.json", ["RushDuel.AddEffect"])):
                (generated / relative).write_text(json.dumps({"functions": [{"name": name} for name in names]}), encoding="utf-8")
            for folder, filename, name in (("Scripts", "cards.cdb", "Standard card"), ("Rush/Scripts", "rush_cards.cdb", "Rush card")):
                scripts = root / folder
                scripts.mkdir(parents=True)
                (scripts / "c123.lua").write_text("RD.AddEffect(c)\nDuel.Draw(tp,1,REASON_EFFECT)", encoding="utf-8")
                with sqlite3.connect(root / filename) as database:
                    database.execute('CREATE TABLE datas (id INTEGER, type INTEGER, atk INTEGER, def INTEGER, level INTEGER, race INTEGER, attribute INTEGER, category INTEGER)')
                    database.execute('CREATE TABLE texts (id INTEGER, name TEXT, desc TEXT)')
                    database.execute('INSERT INTO datas VALUES (123,32777,3000,2500,10,2147483648,1,0)')
                    database.execute('INSERT INTO texts VALUES (123,?,?)', (name, 'Example text'))
                database.close()
            with patch.multiple(site, WORKSPACE=root, GENERATED_DIR=generated,
                                SCRIPTS_DIR=root / 'Scripts', RUSH_SCRIPTS_DIR=root / 'Rush/Scripts',
                                CARDS_DB=root / 'cards.cdb', RUSH_CARDS_DB=root / 'rush_cards.cdb'):
                standard = site.scan_examples()[0][0]
                rush = site.scan_examples('rush')[0][0]
            self.assertEqual(standard['name'], 'Standard card')
            self.assertEqual(rush['name'], 'Rush card')
            self.assertNotIn('Legend', standard['card_type_labels'])
            self.assertIn('Legend', rush['card_type_labels'])
            self.assertIn('Maximum', rush['card_type_labels'])
            self.assertNotIn('RushDuel.AddEffect', standard['api_calls'])
            self.assertEqual(rush['api_links']['RushDuel.AddEffect'], '/rush/api/functions/RushDuel/AddEffect')
            self.assertEqual(rush['api_links']['Duel.Draw'], '/api/functions/Duel/Draw')
            self.assertNotEqual(site.example_link(standard), site.example_link(rush))
            self.assertEqual(rush['race'], 2147483648)

    def test_missing_database_fails_instead_of_silently_losing_card_text(self) -> None:
        with TemporaryDirectory() as directory:
            with self.assertRaises(FileNotFoundError):
                site.load_cards(Path(directory) / 'missing.cdb')

    def test_reading_vendored_wal_snapshot_does_not_create_sidecars(self) -> None:
        with TemporaryDirectory() as directory:
            path = Path(directory) / 'cards.cdb'
            database = sqlite3.connect(path)
            database.execute('PRAGMA journal_mode=WAL')
            database.execute('CREATE TABLE datas (id INTEGER, type INTEGER, atk INTEGER, def INTEGER, level INTEGER, race INTEGER, attribute INTEGER, category INTEGER)')
            database.execute('CREATE TABLE texts (id INTEGER, name TEXT, desc TEXT)')
            database.commit()
            database.close()
            before = path.read_bytes()
            self.assertEqual(site.load_cards(path), {})
            self.assertEqual(path.read_bytes(), before)
            self.assertEqual(sorted(p.name for p in path.parent.iterdir()), ['cards.cdb'])

    def test_generation_preserves_authored_navigation(self) -> None:
        with TemporaryDirectory() as directory:
            docs = Path(directory)
            (docs / '.vitepress').mkdir()
            config = docs / '.vitepress/config.mts'
            config.write_text('// authored lessons and navigation', encoding='utf-8')
            with patch.object(site, 'DOCS_DIR', docs):
                site.write_navigation([])
            self.assertEqual(config.read_text(encoding='utf-8'), '// authored lessons and navigation')
            self.assertTrue((docs / '.vitepress/navigation.generated.json').exists())


if __name__ == "__main__":
    unittest.main()
