DealPlanningMetricses API
=========================

.. list-table::
   :header-rows: 0
   :widths: 32 68

   * - **Vendor docs**
     - https://advertising.amazon.com/API/docs/en-us/api-spec-v1-dealplanningmetricses
   * - **Specification (All Ad Products)**
     - `AmazonAdsAPIALLDealPlanningMetricsesContract_prod_3p.json <https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/AmazonAdsAPIALLDealPlanningMetricsesContract_prod_3p.json>`_
   * - **Class**
     - ``ad_api.api.v1.deal_planning_metricses.DealPlanningMetricses``

Deal planning metrics: query.

Headers: the contract declares ``Amazon-Ads-AccountId`` and
the manager variant ``Amazon-Ads-Manager-AccountId`` as
optional, with ``Amazon-Ads-ClientId`` required, so the
route is marked AccountId + Manager, with the canonical
``Amazon-Advertising-API-Manager-Account`` the client sends;
``selector=`` picks which identifier travels.

.. autoclass:: ad_api.api.v1.deal_planning_metricses.DealPlanningMetricses
   :noindex:
   :no-members:

.. _v1-deal-planning-metricses-query:

query_deal_planning_metricses
-----------------------------

POST /adsApi/v1/query/dealPlanningMetricses -- QueryDealPlanningMetrics

.. automethod:: ad_api.api.v1.deal_planning_metricses.DealPlanningMetricses.query_deal_planning_metricses
   :noindex:
