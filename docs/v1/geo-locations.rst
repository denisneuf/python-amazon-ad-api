GeoLocations API
================

.. list-table::
   :header-rows: 0
   :widths: 32 68

   * - **Vendor docs**
     - https://advertising.amazon.com/API/docs/en-us/api-spec-v1-geolocations
   * - **Specification (All Ad Products)**
     - `AmazonAdsAPIALLGeoLocationsContract_prod_3p.json <https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/AmazonAdsAPIALLGeoLocationsContract_prod_3p.json>`_
   * - **Class**
     - ``ad_api.api.v1.geo_locations.GeoLocations``

Geo locations: create.

Headers: marked AccountId only. The contract declares ``Amazon-Ads-
AccountId`` and the manager variant ``Amazon-Ads-Manager-AccountId`` as
optional, with ``Amazon-Ads-ClientId`` required; only AccountId travels,
so the credentials must carry ``account_id``. No group test is recorded
yet for this create.

.. autoclass:: ad_api.api.v1.geo_locations.GeoLocations
   :noindex:
   :no-members:

.. _v1-geo-locations-create-geo-locations:

create_geo_locations
--------------------

POST /adsApi/v1/create/geoLocations -- CreateGeoLocation

.. automethod:: ad_api.api.v1.geo_locations.GeoLocations.create_geo_locations
   :noindex:
