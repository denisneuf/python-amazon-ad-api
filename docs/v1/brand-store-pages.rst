BrandStorePages API
===================

.. list-table::
   :header-rows: 0
   :widths: 32 68

   * - **Vendor docs**
     - https://advertising.amazon.com/API/docs/en-us/api-spec-v1-brandstorepages
   * - **Specification (All Ad Products)**
     - `AmazonAdsAPIALLBrandStorePagesContract_prod_3p.json <https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/AmazonAdsAPIALLBrandStorePagesContract_prod_3p.json>`_
   * - **Class**
     - ``ad_api.api.v1.brand_store_pages.BrandStorePages``

Store pages, queried by store, edition and page filters, each with exactly one value. The answer carries the page ``content`` itself.

Headers: marked Scope only, as the contract declares (``Amazon-Advertising-API-Scope`` and ``Amazon-Ads-ClientId`` required). Tested on 2026-12-28 with Scope alone: a nonexistent store answered 404, a business error, so the route accepts Scope as declared.

.. autoclass:: ad_api.api.v1.brand_store_pages.BrandStorePages
   :noindex:
   :no-members:

.. _v1-brand-store-pages-query-brand-store-pages:

query_brand_store_pages
-----------------------

POST /adsApi/v1/query/brandStorePages -- QueryBrandStorePage

.. automethod:: ad_api.api.v1.brand_store_pages.BrandStorePages.query_brand_store_pages
   :noindex:
