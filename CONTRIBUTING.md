# Contributing to python-amazon-ad-api

Thanks for helping with this unofficial Python client for the Amazon
Advertising API. Bug reports, feature requests and pull requests are
welcome on [GitHub](https://github.com/denisneuf/python-amazon-ad-api).

## Development setup

The reference Python version is **3.9**: it is what CI runs and what the
package promises (`python_requires >= 3.9`).

```bash
git clone https://github.com/denisneuf/python-amazon-ad-api.git
cd python-amazon-ad-api
python -m venv venv
venv/bin/pip install -r requirements.txt
venv/bin/python -m pytest test -q
```

`requirements.txt` installs the package in editable mode plus pytest.
The runtime dependencies themselves live in `setup.py` and nowhere else.

## How the project is organised

- `ad_api/api/` holds one client class per API family, registered in
  the `__init__.py` of its package with both an import and an entry in
  `__all__`. A test watches that no imported name is forgotten there.
- `specs/contracts.json` registers every Amazon OpenAPI contract the
  client follows, with its URL and hash. A weekly workflow downloads
  the contracts and opens a `spec-update` issue when Amazon changes
  one. The hash is never rewritten automatically: it changes in the
  same commit that implements the contract change.
- Documentation lives in `docs/` and is built by Read the Docs with
  warnings treated as errors, so a docstring that breaks the build
  fails there, not silently.

## Pull requests

- Keep the change to one thing, and add or update tests for it.
- Run the test suite before pushing; CI runs the same suite on
  Python 3.9 and must pass before a merge.
- Only implement operations that the Amazon contract actually lists.
  If a route is deprecated, say so with the replacement, if any.
- Releases are published by the maintainer from a GitHub Release;
  a pull request never needs a version bump. The version lives in
  `ad_api/version.py` only.
