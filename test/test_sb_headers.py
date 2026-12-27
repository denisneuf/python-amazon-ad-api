"""Sponsored Brands routes declare the identity headers their contract asks.

Exceptions are named, not silent: the deprecated v3 campaigns and
adGroups routes match no contract operation, and media upload/complete
sit outside the contract (upload answers 403 SigV4). Routes whose v3
contract declares no identity header are marked Scope and were probed
200 on 2026-12-28.
"""

import ast
import collections
import json
import pathlib
import re
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
SB = ROOT / "ad_api" / "api" / "sb"
SPECS = ROOT / "specs"

IDENTITY = {
    "Amazon-Advertising-API-Scope",
    "Amazon-Ads-AccountId",
    "Amazon-Advertising-API-Manager-Account",
}
IGNORED = {
    "Amazon-Advertising-API-ClientId",
    "Authorization",
    "Content-Type",
    "Accept",
    "Prefer",
    "Accept-Language",
}

# method -> no contract operation matched yet.
SPECIAL = set()
# (module, method) -> no contract operation matched yet.
UNMATCHED = {
    # Deprecated v3 campaigns and adGroups.
    ("campaigns.py", "list_campaigns"),
    ("campaigns.py", "create_campaigns"),
    ("campaigns.py", "edit_campaigns"),
    ("campaigns.py", "get_campaign"),
    ("campaigns.py", "delete_campaign"),
    ("ad_groups.py", "list_ad_groups"),
    ("ad_groups.py", "get_ad_group"),
    # Outside the contract; upload answers 403 SigV4.
    ("media.py", "create_media"),
    ("media.py", "complete_media"),
    # Marked Scope and probed 200; contract parameters are refs the
    # crossing does not resolve, and the v3 contract declares no
    # identity header for the negative/product targeting routes.
    ("budget_rules.py", "get_budget_rules_recommendation"),
    ("negative_product_targeting.py", "list_negative_targets"),
    ("negative_product_targeting.py", "edit_negative_targets"),
    ("negative_product_targeting.py", "create_negative_targets"),
    ("negative_product_targeting.py", "get_negative_target"),
    ("negative_product_targeting.py", "delete_negative_target"),
    ("product_targeting.py", "list_products_targets"),
    ("product_targeting.py", "edit_products_targets"),
    ("product_targeting.py", "create_products_targets"),
    ("product_targeting.py", "delete_products_target"),
}


def contract_operations():
    registry = json.loads((SPECS / "contracts.json").read_text())
    by_module = collections.defaultdict(list)
    for contract in registry.values():
        for module in contract.get("modules", []):
            if module.startswith("sb/"):
                by_module[module].append(contract["file"])

    cache = {}

    def operations(filename):
        if filename not in cache:
            path = SPECS / filename
            found = {}
            if path.exists():
                if path.suffix == ".json":
                    document = json.loads(path.read_text())
                else:
                    import yaml

                    document = yaml.safe_load(path.read_text())
                components = (
                    (document.get("components") or {}).get("parameters") or {}
                )

                def resolve(parameter):
                    if isinstance(parameter, dict) and "$ref" in parameter:
                        return components.get(
                            parameter["$ref"].split("/")[-1], {})
                    return parameter

                for route, item in (document.get("paths") or {}).items():
                    if not isinstance(item, dict):
                        continue
                    shared = [resolve(p) for p in item.get("parameters") or []]
                    for method, operation in item.items():
                        if method not in ("get", "post", "put", "patch",
                                          "delete"):
                            continue
                        if not isinstance(operation, dict):
                            continue
                        headers = [
                            p.get("name")
                            for p in shared
                            + [resolve(p)
                               for p in operation.get("parameters") or []]
                            if isinstance(p, dict) and p.get("in") == "header"
                        ]
                        found[(method.upper(), route)] = headers
            cache[filename] = found
        return cache[filename]

    return by_module, operations


def normalize(route):
    return re.sub(r"\{[^}]+\}", "{}", route)


class SbHeadersTest(unittest.TestCase):
    def test_declared_headers_match_contract(self):
        by_module, operations = contract_operations()
        problems = []
        for path in sorted(SB.glob("*.py")):
            if path.name == "__init__.py":
                continue
            module = "sb/" + path.name
            tree = ast.parse(path.read_text())
            for node in ast.walk(tree):
                if not isinstance(node, ast.FunctionDef):
                    continue
                for decorator in node.decorator_list:
                    if not (isinstance(decorator, ast.Call)
                            and getattr(decorator.func, "id", None)
                            == "sp_endpoint"):
                        continue
                    keywords = {k.arg: k.value for k in decorator.keywords}
                    route = ast.literal_eval(decorator.args[0])
                    method = (ast.literal_eval(keywords["method"])
                              if "method" in keywords else "GET")
                    declared = (ast.literal_eval(keywords["headers"])
                                if "headers" in keywords else None)
                    if node.name in SPECIAL or (path.name, node.name) in UNMATCHED:
                        continue
                    contract_headers = None
                    for filename in by_module.get(module, []):
                        for (verb, contract_route), headers in \
                                operations(filename).items():
                            if verb == method and \
                                    normalize(contract_route) == \
                                    normalize(route):
                                contract_headers = headers
                                break
                        if contract_headers is not None:
                            break
                    if contract_headers is None:
                        problems.append(
                            "%s:%s %s %s matches no contract operation"
                            % (module, node.name, method, route))
                        continue
                    wanted = [h for h in contract_headers
                              if h in IDENTITY]
                    if declared != wanted:
                        problems.append(
                            "%s:%s declares %r, contract asks %r"
                            % (module, node.name, declared, wanted))
        self.assertEqual(problems, [])


if __name__ == "__main__":
    unittest.main()
