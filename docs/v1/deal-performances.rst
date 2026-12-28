DealPerformances API
====================

.. list-table::
   :header-rows: 0
   :widths: 32 68

   * - **Vendor docs**
     - https://advertising.amazon.com/API/docs/en-us/api-spec-v1-dealperformances
   * - **Specification (All Ad Products)**
     - `AmazonAdsAPIALLDealPerformancesContract_prod_3p.json <https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/AmazonAdsAPIALLDealPerformancesContract_prod_3p.json>`_
   * - **Class**
     - ``ad_api.api.v1.deal_performances.DealPerformances``

Deal performances: query.

Headers: the contract declares ``Amazon-Ads-AccountId`` and
the manager variant ``Amazon-Ads-Manager-AccountId`` as
optional, with ``Amazon-Ads-ClientId`` required, so the
route is marked AccountId + Manager, with the canonical
``Amazon-Advertising-API-Manager-Account`` the client sends;
``selector=`` picks which identifier travels.

.. autoclass:: ad_api.api.v1.deal_performances.DealPerformances
   :noindex:
   :no-members:

.. _v1-deal-performances-query:

query_deal_performances
-----------------------

POST /adsApi/v1/query/dealPerformances -- QueryDealPerformance

.. automethod:: ad_api.api.v1.deal_performances.DealPerformances.query_deal_performances
   :noindex:
