LocationIndexes API
===================

.. list-table::
   :header-rows: 0
   :widths: 32 68

   * - **Vendor docs**
     - https://advertising.amazon.com/API/docs/en-us/api-spec-v1-locationindexes
   * - **Specification (All Ad Products)**
     - `AmazonAdsAPIALLLocationIndexesContract_prod_3p.json <https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/AmazonAdsAPIALLLocationIndexesContract_prod_3p.json>`_
   * - **Class**
     - ``ad_api.api.v1.location_indexes.LocationIndexes``

Location indexes: create, list, retrieve and update.

Headers: marked AccountId only. The contract declares ``Amazon-Ads-
AccountId`` and the manager variant ``Amazon-Ads-Manager-AccountId`` as
optional, with ``Amazon-Ads-ClientId`` required; only AccountId travels,
so a Scope-only account cannot call these. Tested on 2026-12-28: list
answered 200 with an account carrying profile, account and manager
identifiers and 401 with a Scope-only account.

.. autoclass:: ad_api.api.v1.location_indexes.LocationIndexes
   :noindex:
   :no-members:

.. _v1-location-indexes-create-location-index:

create_location_index
---------------------

POST /adsApi/v1/create/locationIndexes -- CreateLocationIndex

.. automethod:: ad_api.api.v1.location_indexes.LocationIndexes.create_location_index
   :noindex:

.. _v1-location-indexes-list-location-indexes:

list_location_indexes
---------------------

GET /adsApi/v1/locationIndexes -- ListLocationIndex

.. automethod:: ad_api.api.v1.location_indexes.LocationIndexes.list_location_indexes
   :noindex:

.. _v1-location-indexes-retrieve-location-indexes:

retrieve_location_indexes
-------------------------

POST /adsApi/v1/retrieve/locationIndexes -- RetrieveLocationIndex

.. automethod:: ad_api.api.v1.location_indexes.LocationIndexes.retrieve_location_indexes
   :noindex:

.. _v1-location-indexes-update-location-indexes:

update_location_indexes
-----------------------

POST /adsApi/v1/update/locationIndexes -- UpdateLocationIndex

.. automethod:: ad_api.api.v1.location_indexes.LocationIndexes.update_location_indexes
   :noindex:
