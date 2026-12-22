# Release Notes - python-amazon-ad-api v2.6.18

## Summary
This release syncs 13 Amazon Ads API contracts from issue #353 and includes minor docstring fixes.

## Changes

### 📦 Contract sync (issue #353)
Updated `specs/` and `specs/contracts.json` with new contract versions for 13 Amazon Ads API contracts:
- Amazon Ads API v1 (merged), Ad extensions, Ad groups, Ads, Campaigns, Portfolios, Recommendations, Reports, Targets
- Billing, DSP Ad Creative, Deals

### 📚 Documentation fixes
- `reports.py`: added `formatOptions (CreateFormatOptions)` to `ReportCreate` request body schema
- `ad_groups.py`: marked `dailyMinSpendValue` as nullable in `budgetSettings`

### 📦 Version
- `setup.py`: 2.6.17 → 2.6.18
- `setup.cfg`: 2.6.17 → 2.6.18
- `ad_api/version.py`: 2.6.17 → 2.6.18

## Migration Notes
- No breaking changes — documentation and contract sync only
- All endpoints maintain existing signatures and behavior

---

# Release Notes - python-amazon-ad-api v2.6.17

## Summary
This release completes the comprehensive docstring improvement initiative started in v2.6.16, covering all DSP API endpoints with detailed RST-compatible docstrings using `list-table` schemas for request/response bodies.

## Changes

### 📚 Documentation (MEJORAR - 19 files, ~110 methods)
Complete rewrite of docstrings for all remaining DSP endpoint files with:
- **RST `list-table` schemas** for request/response bodies (Sphinx-compatible)
- **Media type per method** (not class-level) — matches `conversions.py` pattern
- **Blank lines before section headers** — prevents "Explicit markup ends without a blank line"
- **`fill_query_params()`** for path parameters (decorator uses `{}`, not `{param}`)
- **Required headers documented**: `Amazon-Advertising-API-Scope`, `Amazon-Ads-AccountId`
- **`Amazon-Advertising-API-ClientId`** noted as auto-sent by `client.py`

Files updated:
- `frequency_groups.py` (10 methods)
- `deal_proposals.py` (19 methods)
- `inventory_groups.py` (9 methods)
- `deals.py` (8 methods)
- `deal_permissions.py` (8 methods)
- `bid_adjustments.py` (8 methods)
- `campaign_flights.py` (4 methods)
- `ad_creative_association.py` (6 methods)
- `advertiser.py` (2 methods)
- `combined_audiences.py` (2 methods)
- `conversion_tracking_products.py` (3 methods)
- `creatives.py` (14 methods)
- `deals_management.py` (2 methods)
- `quick_actions.py` (5 methods)
- `guidance.py` (3 methods)
- `frequency_associations.py` (6 methods)
- `inherited_settings.py` (6 methods)
- `frequency_insights.py` (2 methods)
- `seats_management.py` (3 methods)

### 🔧 Critical Fixes (from v2.6.16 / PR #352)
- 10 CRITICAL files (1 method each) — docstrings completed and merged
- RTD build fix: removed `_build/` from git, updated `.gitignore`
- Sphinx local build: 0 new warnings (only 1 preexisting `autoclass` directive)

### 📦 Version
- `setup.py`: 2.6.16 → 2.6.17
- `setup.cfg`: 2.6.16 → 2.6.17
- `ad_api/version.py`: 2.6.15 → 2.6.17

## Migration Notes
- No breaking changes — documentation-only release
- All endpoints maintain existing signatures and behavior
- RTD builds now pass cleanly

## Links
- GitHub Release: https://github.com/denisneuf/python-amazon-ad-api/releases/tag/v2.6.17
- PyPI: https://pypi.org/project/python-amazon-ad-api/2.6.17/
- ReadTheDocs: https://python-amazon-ad-api.readthedocs.io/