Ad library API
==============

.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/ad-library
    * - **Specification**
      - `https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/AdLibraryAPI_prod_3p.json <https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/AdLibraryAPI_prod_3p.json>`_
    * - **Class**
      - ``ad_api.api.ad_library.AdLibrary``

Ad library operations.

.. autoclass:: ad_api.api.ad_library.AdLibrary
   :noindex:
   :no-members:

.. _ad-library-get-ad:

get_ad
------

GET /adRepository/ads/{id} -- GetAdsByID

Retrieves a single advertisement metadata specified by its id from the ad
repository.

.. automethod:: ad_api.api.ad_library.AdLibrary.get_ad
   :noindex:

.. _ad-library-list-ads:

list_ads
--------

POST /adRepository/ads/list -- ListAds

Paginated API for retrieving, listing, and searching through the ad
repository.

.. automethod:: ad_api.api.ad_library.AdLibrary.list_ads
   :noindex:
