BrandStores API
===============

.. list-table::
   :header-rows: 0
   :widths: 32 68

   * - **Vendor docs**
     - https://advertising.amazon.com/API/docs/en-us/api-spec-v1-brandstores
   * - **Specification (All Ad Products)**
     - `AmazonAdsAPIALLBrandStoresContract_prod_3p.json <https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/AmazonAdsAPIALLBrandStoresContract_prod_3p.json>`_
   * - **Class**
     - ``ad_api.api.v1.brand_stores.BrandStores``

Brand stores, queried by exactly one store name. The ``storeId`` returned feeds the rest of the Brand Store entities.

Headers: marked Scope + AccountId, as the contract declares (both optional, ``Amazon-Ads-ClientId`` required), so ``selector=`` decides when the credentials carry both identifiers. Tested on 2026-12-28: Scope answered 200; AccountId alone answered 400, profile required.

.. autoclass:: ad_api.api.v1.brand_stores.BrandStores
   :noindex:
   :no-members:

.. _v1-brand-stores-query-brand-stores:

query_brand_stores
------------------

POST /adsApi/v1/query/brandStores -- QueryBrandStore

.. automethod:: ad_api.api.v1.brand_stores.BrandStores.query_brand_stores
   :noindex:
