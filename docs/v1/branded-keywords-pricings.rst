BrandedKeywordsPricings API
===========================

.. list-table::
   :header-rows: 0
   :widths: 32 68

   * - **Vendor docs**
     - https://advertising.amazon.com/API/docs/en-us/api-spec-v1-brandedkeywordspricings
   * - **Specification (All Ad Products)**
     - `AmazonAdsAPIALLBrandedKeywordsPricingsContract_prod_3p.json <https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/AmazonAdsAPIALLBrandedKeywordsPricingsContract_prod_3p.json>`_
   * - **Class**
     - ``ad_api.api.v1.branded_keywords_pricings.BrandedKeywordsPricings``

Sponsored Brands branded keywords pricing, created for a deal.

Headers: marked Scope + AccountId, as the contract declares (both optional, ``Amazon-Ads-ClientId`` required), so ``selector=`` decides when the credentials carry both identifiers. Tested on 2026-12-28 with both selectors: 400 validation either way, a body answer and not an identity-header rejection.

.. autoclass:: ad_api.api.v1.branded_keywords_pricings.BrandedKeywordsPricings
   :noindex:
   :no-members:

.. _v1-branded-keywords-pricings-create-sb-branded-keywords-pricings:

create_sb_branded_keywords_pricings
-----------------------------------

POST /adsApi/v1/create/brandedKeywordsPricings/sb -- SBCreateBrandedKeywordsPricing

.. automethod:: ad_api.api.v1.branded_keywords_pricings.BrandedKeywordsPricings.create_sb_branded_keywords_pricings
   :noindex:
