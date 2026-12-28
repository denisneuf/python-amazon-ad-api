Recommendations API
===================

.. list-table::
   :header-rows: 0
   :widths: 32 68

   * - **Vendor docs**
     - https://advertising.amazon.com/API/docs/en-us/api-spec-v1-recommendations
   * - **Specification (All Ad Products)**
     - `AmazonAdsAPIALLRecommendationsContract_prod_3p.json <https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/AmazonAdsAPIALLRecommendationsContract_prod_3p.json>`_
   * - **Specification (Sponsored Brands)**
     - `AmazonAdsAPISBRecommendationsContract_prod_3p.json <https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/AmazonAdsAPISBRecommendationsContract_prod_3p.json>`_
   * - **Class**
     - ``ad_api.api.v1.recommendations.Recommendations``

Recommendations: Sponsored Brands create, query and list.

Headers: one mark per method. The Sponsored Brands create is marked
Scope + AccountId, as the contract declares both as optional with
``Amazon-Ads-ClientId`` required, so ``selector=`` decides when the
credentials carry both identifiers; no successful group test is recorded
yet for it. The query carries no identity header (``headers=[]``), as
its contract declares only ``Amazon-Ads-ClientId`` as required; tested
on 2026-12-28, it answered 400 on the body (``accessRequestedAccounts``
required), not on the header. The list is marked AccountId only; its
contract also declares the manager variant ``Amazon-Ads-Manager-
AccountId`` as optional, and no group test is recorded yet for it.

.. autoclass:: ad_api.api.v1.recommendations.Recommendations
   :noindex:
   :no-members:

.. _v1-recommendations-create-recommendations-sb:

create_recommendations_sb
-------------------------

POST /adsApi/v1/create/recommendations/sb -- SBCreateRecommendation

.. automethod:: ad_api.api.v1.recommendations.Recommendations.create_recommendations_sb
   :noindex:

.. _v1-recommendations-query-recommendations:

query_recommendations
---------------------

POST /adsApi/v1/query/recommendations -- QueryRecommendation

.. automethod:: ad_api.api.v1.recommendations.Recommendations.query_recommendations
   :noindex:

.. _v1-recommendations-list-recommendations:

list_recommendations
--------------------

GET /adsApi/v1/recommendations -- ListRecommendation

.. automethod:: ad_api.api.v1.recommendations.Recommendations.list_recommendations
   :noindex:
