import json
import subprocess
import tempfile
import unittest
from pathlib import Path

from Tools.FunctionDocs import generate_function_docs as api
from Tools.FunctionDocs.rush_function_docs import generate_rush_docs, prose


class RushReferenceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.workspace = Path(__file__).resolve().parents[2]
        cls.temporary = tempfile.TemporaryDirectory()
        cls.output = Path(cls.temporary.name)
        cls.count, cls.constant_count = generate_rush_docs(cls.workspace, cls.output, api)
        cls.payload = json.loads((cls.output / "api_functions.generated.json").read_text(encoding="utf-8"))
        cls.docs = {doc["name"]: doc for doc in cls.payload["functions"]}

    @classmethod
    def tearDownClass(cls):
        cls.temporary.cleanup()

    def test_multiline_signatures_keep_all_parameters(self):
        doc = self.docs["RushDuel.CostSendMatchToGrave"]
        self.assertEqual([param["name"] for param in doc["params"]], [
            "filter", "field", "min", "max", "except_self", "hint_selection",
            "confirm", "set_label_before", "set_object_before", "set_label_after", "set_object_after",
        ])
        self.assertEqual(doc["returns"][0]["type"], "any")

    def test_bootstrap_order_selects_the_runtime_definition(self):
        doc = self.docs["RushDuel.ConfirmCardFilter"]
        self.assertTrue(doc["source_files"][0]["path"].endswith("RDRitual.lua"))
        shadowed = self.payload["metadata"]["shadowed_declarations"]
        self.assertEqual(len(shadowed), 1)
        self.assertTrue(shadowed[0]["replaced"]["path"].endswith("RDFusion.lua"))

    def test_public_names_and_aliases_stay_separate_from_native_api(self):
        self.assertEqual(len(self.docs), self.count)
        for doc in self.docs.values():
            self.assertEqual(doc["namespace"], "RushDuel")
            self.assertFalse(doc["short_name"].startswith("_"))
            self.assertFalse(doc["core_binding"])
            self.assertEqual(doc["aliases"], ["RD." + doc["short_name"]])
            page = self.output / "wiki" / "api" / "functions" / "RushDuel" / (doc["short_name"] + ".md")
            self.assertTrue(page.is_file(), doc["name"])

    def test_editor_exports_include_both_aliases_and_only_constants(self):
        records = api.parse_bullet_file(self.output / "_function_english.generated.txt")
        self.assertIn("RD.AddMaximumProcedure", records)
        self.assertIn("RushDuel.AddMaximumProcedure", records)
        constants = api.parse_constant_docs(self.output / "constant_english.generated.lua", self.output, "test")
        self.assertEqual(len(constants), self.constant_count)
        self.assertEqual(constants["TYPE_LEGEND"].value, "0x8")
        self.assertEqual(constants["TYPE_MAXIMUM"].value, "0x8000")
        self.assertEqual(constants["CARD_CODE_ZeILuNoIBuTsu"].value, "120000012")
        for line in (self.output / "constant_english.generated.lua").read_text(encoding="utf-8").splitlines():
            self.assertTrue(line.startswith("--") or " = " in line)

    def test_reviewed_return_contracts_do_not_claim_void_for_factories(self):
        self.assertEqual(self.docs["RushDuel.CostPayLP"]["returns"][0]["type"], "function")
        self.assertEqual(self.docs["RushDuel.Select"]["returns"][0]["type"], "Group|nil")
        self.assertEqual(self.docs["RushDuel.AddMaximumProcedure"]["returns"], [])

    def test_long_implementations_can_be_expanded_after_the_example(self):
        pages = self.output / "wiki/api/functions/RushDuel"
        long_page = (pages / "AddMaximumProcedure.md").read_text(encoding="utf-8")
        self.assertLess(long_page.index("## Example"), long_page.index("## Source"))
        self.assertIn("::: details Read the full Lua implementation\n\n```lua\nfunction RushDuel.AddMaximumProcedure", long_page)
        self.assertTrue(long_page.rstrip().endswith("end\n```\n\n:::"))
        short_page = (pages / "IsDefense.md").read_text(encoding="utf-8")
        self.assertIn("```lua\nfunction RushDuel.IsDefense", short_page)
        self.assertNotIn("::: details", short_page)

    def test_summary_only_helpers_keep_their_declared_arguments(self):
        helper = self.docs["RushDuel.RitualOperation"]
        self.assertEqual(helper["english_status"], "reviewed_summary")
        self.assertEqual(helper["returns"][0]["type"], "any")
        signature = "RushDuel.RitualOperation(" + ", ".join(p["name"] for p in helper["params"]) + ")"
        page = (self.output / "wiki/api/functions/RushDuel/RitualOperation.md").read_text(encoding="utf-8")
        self.assertIn(signature, page)
        self.assertIn(helper["description_en"][0], page)

    def test_rush_source_links_point_to_the_active_vendored_line(self):
        helper = self.docs["RushDuel.ConfirmCardFilter"]
        source = helper["source_files"][0]
        path, line = source["path"], source["line"]
        page = (self.output / "wiki/api/functions/RushDuel/ConfirmCardFilter.md").read_text(encoding="utf-8")
        self.assertIn(f"https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/{path}#L{line}", page)
        self.assertIn("function RushDuel.ConfirmCardFilter(", api.read_text(self.workspace / path).splitlines()[line - 1])

    def test_prose_escapes_html_without_damaging_inline_code(self):
        self.assertEqual(prose("Loads c<code>.lua; use `count < 2`."),
                         "Loads c&lt;code&gt;.lua; use `count < 2`.")
        page = (self.output / "wiki/api/functions/RushDuel/AlternateCard.md").read_text(encoding="utf-8")
        self.assertIn("c&lt;code&gt;.lua", page)
        self.assertNotIn("c<code>.lua", page)
        unreviewed = (self.output / "wiki/api/functions/RushDuel/ConfirmCardFilter.md").read_text(encoding="utf-8")
        self.assertIn("### Upstream source comment\n\n```text", unreviewed)


class ReturnAuditTests(unittest.TestCase):
    def test_return_audit_distinguishes_callbacks_from_the_enclosing_helper(self):
        source = """function Auxiliary.Register()
    if copying then return end
    local check = function() return true end
    local function factory() return function() return 1 end end
    --[=[ return 2 ]=]
    log("return false", [=[ end return nil ]=])
end
Auxiliary.Select = function()
    if active then return -- read the following expression
        "result"
    end
end
function Auxiliary.Predicate() return function() return true end end
"""
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            (root / "helper.lua").write_text(source, encoding="utf-8")
            for line, expected in ((1, False), (8, True), (13, True)):
                with self.subTest(line=line):
                    ref = api.SourceRef("helper.lua", line, "utility")
                    self.assertEqual(api.source_span_contains_return(ref, root), expected)


class NativeCacheTests(unittest.TestCase):
    def test_missing_external_core_retains_cached_bindings_without_stub(self):
        with tempfile.TemporaryDirectory() as temporary:
            workspace = Path(temporary)
            out = workspace / "Generated" / "FunctionDocs" / "api_functions.generated.json"
            doc = api.FunctionDoc(
                name="Card.GetCardType", namespace="Card", short_name="GetCardType",
                params=[], returns=[], core_binding=True,
                source_files=[api.SourceRef(r"D:\cached-checkout\libcard.cpp", 1, "core")],
            )
            commit = "abc12345" * 5
            api.write_json(out, [doc], {"ygopro_core_commit": commit})
            metadata = {}
            docs = api.load_all_function_docs(workspace, workspace / "absent-core", metadata)
            self.assertIn("Card.GetCardType", docs)
            self.assertTrue(docs["Card.GetCardType"].core_binding)
            self.assertEqual(docs["Card.GetCardType"].returns[0].type, "int")
            self.assertEqual(metadata["ygopro_core_commit"], commit)
            api.write_text(workspace / "Define/def.lua", "function Card.GetCardType() end\n")
            docs = api.load_all_function_docs(workspace, workspace / "absent-core", metadata)
            api.write_wiki_pages(workspace / "wiki", docs.values(), [], workspace, metadata["ygopro_core_commit"])
            page = api.read_text(workspace / "wiki/api/functions/Card/GetCardType.md")
            self.assertIn(f"[`libcard.cpp:1`](https://github.com/Fluorohydride/ygopro-core/blob/{commit}/libcard.cpp#L1)", page)
            self.assertIn("[`Define/def.lua:1`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L1)", page)
            self.assertNotIn("cached-checkout", page)

            for old_metadata in ({}, {"ygopro_core_commit": "main"}):
                api.write_json(out, [doc], old_metadata)
                api.load_all_function_docs(workspace, workspace / "absent-core", metadata)
                self.assertIsNone(metadata["ygopro_core_commit"])
                self.assertEqual(api.markdown_source(doc.source_files[0], metadata["ygopro_core_commit"]), "`libcard.cpp:1`")

    def test_live_core_links_require_a_committed_binding_file(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            self.assertIsNone(api.core_source_commit(root))
            git = ["git", "-C", str(root), "-c", "user.name=Test", "-c", "user.email=test@example.invalid",
                   "-c", "commit.gpgsign=false"]
            subprocess.run([*git, "init", "--quiet"], check=True, capture_output=True)
            binding = root / "libcard.cpp"
            api.write_text(binding, "// binding\n")
            subprocess.run([*git, "add", "libcard.cpp"], check=True, capture_output=True)
            subprocess.run([*git, "commit", "--quiet", "-m", "Record test binding"], check=True, capture_output=True)
            commit = subprocess.check_output([*git, "rev-parse", "HEAD"], text=True).strip()
            api.write_text(root / "notes", "Unrelated local file\n")
            self.assertEqual(api.core_source_commit(root), commit)
            api.write_text(binding, "// local change shifts the binding lines\n")
            self.assertIsNone(api.core_source_commit(root))


if __name__ == "__main__":
    unittest.main()
