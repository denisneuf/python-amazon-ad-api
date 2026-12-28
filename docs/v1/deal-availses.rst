DealAvailses API
================

.. list-table::
   :header-rows: 0
   :widths: 32 68

   * - **Vendor docs**
     - https://advertising.amazon.com/API/docs/en-us/api-spec-v1-dealavailses
   * - **Specification (All Ad Products)**
     - `AmazonAdsAPIALLDealAvailsesContract_prod_3p.json <https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/AmazonAdsAPIALLDealAvailsesContract_prod_3p.json>`_
   * - **Class**
     - ``ad_api.api.v1.deal_availses.DealAvailses``

Deal avails: query.

Headers: the contract declares ``Amazon-Ads-AccountId`` and
the manager variant ``Amazon-Ads-Manager-AccountId`` as
optional, with ``Amazon-Ads-ClientId`` required, so the
route is marked AccountId + Manager, with the canonical
``Amazon-Advertising-API-Manager-Account`` the client sends;
``selector=`` picks which identifier travels.

.. autoclass:: ad_api.api.v1.deal_availses.DealAvailses
   :noindex:
   :no-members:

.. _v1-deal-availses-query:

query_deal_availses
-------------------

POST /adsApi/v1/query/dealAvailses -- QueryDealAvails

.. automethod:: ad_api.api.v1.deal_availses.DealAvailses.query_deal_availses
   :noindex:
