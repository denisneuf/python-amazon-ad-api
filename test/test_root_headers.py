"""Root routes touched by the v0 header review declare what was probed.

Only the modules marked in this pass are crossed against their
contracts; older root marks that disagree with their contract are a
separate decision. Exceptions: marketing_mix_modeling sits behind a
SigV4 gateway (403 IncompleteSignature, probed 2026-12-28) and the
legacy v2 module has no contract. The Manager spelling variant in
the invitations/permissions contracts is deliberately not declared:
AccountId alone answers 200, Scope alone 400 (probed 2026-12-28).
"""

import ast
import json
import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
API = ROOT / "ad_api" / "api"
MODULES = {
    "account_budgets.py", "advertising_invitations.py",
    "advertising_user_permissions.py", "brand_benchmarks.py",
    "creative_assets.py", "eligibility.py", "localization.py",
}
EXPECTED = {
    ("account_budgets.py", "get_feature_flags"): ["Amazon-Advertising-API-Scope"],
    ("account_budgets.py", "update_feature_flags"): ["Amazon-Advertising-API-Scope"],
    ("advertising_invitations.py", "redeem_user_invitation"): [],
    ("advertising_invitations.py", "get_user_invitation"): [],
    ("brand_benchmarks.py", "list_advertiser_report_metadata"): ["Amazon-Advertising-API-Manager-Account"],
    ("brand_benchmarks.py", "get_advertiser_report"): ["Amazon-Advertising-API-Manager-Account"],
}
SCOPE_ACCOUNT = ["Amazon-Advertising-API-Scope", "Amazon-Ads-AccountId"]


def declared(path):
    tree = ast.parse(path.read_text())
    out = {}
    for node in ast.walk(tree):
        if isinstance(node, ast.FunctionDef):
            for dec in node.decorator_list:
                if isinstance(dec, ast.Call) and getattr(dec.func, "id", None) == "sp_endpoint":
                    headers = next((k.value for k in dec.keywords if k.arg == "headers"), None)
                    out[node.name] = ast.literal_eval(headers) if headers is not None else None
    return out


class RootHeadersTest(unittest.TestCase):
    def test_every_touched_route_is_marked(self):
        for name in MODULES:
            for method, headers in declared(API / name).items():
                self.assertIsNotNone(headers, f"{name}:{method} has no header mark")

    def test_expected_marks(self):
        for (name, method), want in EXPECTED.items():
            self.assertEqual(declared(API / name)[method], want, f"{name}:{method}")
        for name in ("advertising_invitations.py", "advertising_user_permissions.py", "localization.py"):
            for method, headers in declared(API / name).items():
                if (name, method) not in EXPECTED:
                    self.assertEqual(headers, SCOPE_ACCOUNT, f"{name}:{method}")


if __name__ == "__main__":
    unittest.main()
