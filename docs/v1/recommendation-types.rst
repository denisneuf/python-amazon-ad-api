RecommendationTypes API
=======================

.. list-table::
   :header-rows: 0
   :widths: 32 68

   * - **Vendor docs**
     - https://advertising.amazon.com/API/docs/en-us/api-spec-v1-recommendationtypes
   * - **Specification (All Ad Products)**
     - `AmazonAdsAPIALLRecommendationTypesContract_prod_3p.json <https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/AmazonAdsAPIALLRecommendationTypesContract_prod_3p.json>`_
   * - **Class**
     - ``ad_api.api.v1.recommendation_types.RecommendationTypes``

Recommendation types: Sponsored Brands query.

Headers: marked Scope + AccountId, as the contract declares both as
optional with ``Amazon-Ads-ClientId`` required, so ``selector=`` decides
when the credentials carry both identifiers. Tested on 2026-12-28 with
an account carrying profile, account and manager identifiers: the query
answered 200 with both selectors.

.. autoclass:: ad_api.api.v1.recommendation_types.RecommendationTypes
   :noindex:
   :no-members:

.. _v1-recommendation-types-query-sb-recommendation-types:

query_sb_recommendation_types
-----------------------------

POST /adsApi/v1/query/recommendationTypes/sb -- SBQueryRecommendationType

.. automethod:: ad_api.api.v1.recommendation_types.RecommendationTypes.query_sb_recommendation_types
   :noindex:
