Store insights
==============

.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/stores/open-api
    * - **Specification**
      - `https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/Stores_prod_3p.json <https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/Stores_prod_3p.json>`_
    * - **Class**
      - ``ad_api.api.stores.Stores``

Read engagement and insight metrics for a Brand Store. Both routes are keyed by the brand entity id and both answer a versioned media type: the client asks for v1 by default and the service picks the shape of the answer from it. The 3.0 contract declares both as POST, which is why they carry a body even though they only read.

.. autoclass:: ad_api.api.stores.Stores
   :noindex:
   :no-members:

.. _store-insights-get-asin-engagement-for-store:

get_asin_engagement_for_store
-----------------------------

POST /stores/{brandEntityId}/asinMetrics -- getAsinEngagementForStore

.. automethod:: ad_api.api.stores.Stores.get_asin_engagement_for_store
   :noindex:

.. _store-insights-get-insights-for-store-api:

get_insights_for_store_api
--------------------------

POST /stores/{brandEntityId}/insights -- getInsightsForStoreAPI

.. automethod:: ad_api.api.stores.Stores.get_insights_for_store_api
   :noindex:
