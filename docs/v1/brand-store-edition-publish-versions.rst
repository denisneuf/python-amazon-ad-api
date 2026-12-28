BrandStoreEditionPublishVersions API
====================================

.. list-table::
   :header-rows: 0
   :widths: 32 68

   * - **Vendor docs**
     - https://advertising.amazon.com/API/docs/en-us/api-spec-v1-brandstoreeditionpublishversions
   * - **Specification (All Ad Products)**
     - `AmazonAdsAPIALLBrandStoreEditionPublishVersionsContract_prod_3p.json <https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/AmazonAdsAPIALLBrandStoreEditionPublishVersionsContract_prod_3p.json>`_
   * - **Class**
     - ``ad_api.api.v1.brand_store_edition_publish_versions.BrandStoreEditionPublishVersions``

Store edition publish versions: query one, and move its state between draft and publish. Query requires store, edition and publish status filters, each with exactly one value; only ``DRAFT`` can be queried.

Headers: both methods are marked Scope only, as the contract declares (``Amazon-Advertising-API-Scope`` and ``Amazon-Ads-ClientId`` required). Tested on 2026-12-28 with Scope alone: a nonexistent store answered 404, a business error, so the route accepts Scope as declared.

.. autoclass:: ad_api.api.v1.brand_store_edition_publish_versions.BrandStoreEditionPublishVersions
   :noindex:
   :no-members:

.. _v1-brand-store-edition-publish-versions-query-brand-store-edition-publish-versions:

query_brand_store_edition_publish_versions
------------------------------------------

POST /adsApi/v1/query/brandStoreEditionPublishVersions -- QueryBrandStoreEditionPublishVersion

.. automethod:: ad_api.api.v1.brand_store_edition_publish_versions.BrandStoreEditionPublishVersions.query_brand_store_edition_publish_versions
   :noindex:

.. _v1-brand-store-edition-publish-versions-update-brand-store-edition-publish-versions:

update_brand_store_edition_publish_versions
-------------------------------------------

POST /adsApi/v1/update/brandStoreEditionPublishVersions -- UpdateBrandStoreEditionPublishVersion

.. automethod:: ad_api.api.v1.brand_store_edition_publish_versions.BrandStoreEditionPublishVersions.update_brand_store_edition_publish_versions
   :noindex:
