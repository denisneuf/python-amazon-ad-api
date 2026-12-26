import ast
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class PublicExportsTestCase(unittest.TestCase):
    def test_ad_api_exposes_version(self):
        import ad_api
        from ad_api.version import __version__

        self.assertEqual(ad_api.__version__, __version__)

    def test_every_imported_name_is_in_all(self):
        # A family added to an __init__ but forgotten in __all__ is
        # invisible to star imports and to tools that read __all__ as
        # the public surface. That happened with Sponsored TV and with
        # Snapshots in Sponsored Display.
        for path in sorted((ROOT / 'ad_api').rglob('__init__.py')):
            tree = ast.parse(path.read_text(encoding='utf-8'))
            imported = set()
            all_names = None
            for node in tree.body:
                if isinstance(node, ast.ImportFrom):
                    for alias in node.names:
                        imported.add(alias.asname or alias.name)
                elif isinstance(node, ast.Import):
                    for alias in node.names:
                        imported.add((alias.asname or alias.name).split('.')[0])
                elif (isinstance(node, ast.Assign)
                      and getattr(node.targets[0], 'id', '') == '__all__'):
                    all_names = {elt.value for elt in node.value.elts
                                 if isinstance(elt, ast.Constant)}
            if all_names is None:
                continue
            missing = imported - all_names
            self.assertEqual(
                missing, set(),
                '%s imports %s but __all__ does not list them'
                % (path.relative_to(ROOT), sorted(missing)),
            )


if __name__ == '__main__':
    unittest.main(verbosity=2)
