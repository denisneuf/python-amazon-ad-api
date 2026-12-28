BrandStoreEditions API
======================

.. list-table::
   :header-rows: 0
   :widths: 32 68

   * - **Vendor docs**
     - https://advertising.amazon.com/API/docs/en-us/api-spec-v1-brandstoreeditions
   * - **Specification (All Ad Products)**
     - `AmazonAdsAPIALLBrandStoreEditionsContract_prod_3p.json <https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/AmazonAdsAPIALLBrandStoreEditionsContract_prod_3p.json>`_
   * - **Class**
     - ``ad_api.api.v1.brand_store_editions.BrandStoreEditions``

Store editions, listed by ``brandStoreId``. The ``editionId`` returned is what BrandStoreEditionPublishVersions filters on.

Headers: marked Scope only, as the contract declares (``Amazon-Advertising-API-Scope`` and ``Amazon-Ads-ClientId`` required).

.. autoclass:: ad_api.api.v1.brand_store_editions.BrandStoreEditions
   :noindex:
   :no-members:

.. _v1-brand-store-editions-list-brand-store-editions:

list_brand_store_editions
-------------------------

GET /adsApi/v1/brandStoreEditions -- ListBrandStoreEdition

.. automethod:: ad_api.api.v1.brand_store_editions.BrandStoreEditions.list_brand_store_editions
   :noindex:
