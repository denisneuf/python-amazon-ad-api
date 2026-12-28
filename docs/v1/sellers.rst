Sellers API
===========

.. list-table::
   :header-rows: 0
   :widths: 32 68

   * - **Vendor docs**
     - https://advertising.amazon.com/API/docs/en-us/api-spec-v1-sellers
   * - **Specification (All Ad Products)**
     - `AmazonAdsAPIALLSellersContract_prod_3p.json <https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/AmazonAdsAPIALLSellersContract_prod_3p.json>`_
   * - **Class**
     - ``ad_api.api.v1.sellers.Sellers``

Sellers: query.

Headers: the contract declares ``Amazon-Ads-AccountId`` and
the manager variant ``Amazon-Ads-Manager-AccountId`` as
optional, with ``Amazon-Ads-ClientId`` required, so the
routes are marked AccountId + Manager, with the canonical
``Amazon-Advertising-API-Manager-Account`` the client sends;
``selector=`` picks which identifier travels. No group test
is recorded yet.

.. autoclass:: ad_api.api.v1.sellers.Sellers
   :noindex:
   :no-members:

.. _v1-sellers-query-sellers:

query_sellers
-------------

POST /adsApi/v1/query/sellers -- QuerySeller

.. automethod:: ad_api.api.v1.sellers.Sellers.query_sellers
   :noindex:
