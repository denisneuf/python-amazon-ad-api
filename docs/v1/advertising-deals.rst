AdvertisingDeals API
====================

.. list-table::
   :header-rows: 0
   :widths: 32 68

   * - **Vendor docs**
     - https://advertising.amazon.com/API/docs/en-us/api-spec-v1-advertisingdeals
   * - **Specification (All Ad Products)**
     - `AmazonAdsAPIALLAdvertisingDealsContract_prod_3p.json <https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/AmazonAdsAPIALLAdvertisingDealsContract_prod_3p.json>`_
   * - **Specification (Sponsored Brands)**
     - `AmazonAdsAPISBAdvertisingDealsContract_prod_3p.json <https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/AmazonAdsAPISBAdvertisingDealsContract_prod_3p.json>`_
   * - **Specification (Amazon DSP)**
     - `AmazonAdsAPIDSPAdvertisingDealsContract_prod_3p.json <https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/AmazonAdsAPIDSPAdvertisingDealsContract_prod_3p.json>`_
   * - **Class**
     - ``ad_api.api.v1.advertising_deals.AdvertisingDeals``

Advertising deal operations. The generic routes serve Amazon DSP;
Sponsored Brands has its own ``/sb`` routes, the only ones with a
delete. Query on the generic route requires ``adProductFilter``.

Headers: all seven methods are marked AccountId + Scope, as the
contract declares (``Amazon-Ads-AccountId`` required on the generic
routes and optional on the ``/sb`` ones, ``Amazon-Ads-ClientId``
required and, on ``/sb``, ``Amazon-Advertising-API-Scope`` optional).
Tested on 2026-12-28, though, with ``Amazon-Ads-AccountId``
travelling Amazon answered 400, "Unable to parse advertiserId from
gateway header", and with Scope alone it answered 200. When the
credentials carry both identifiers, use ``selector='profile_id'``
so only Scope travels. See Credential headers.

.. autoclass:: ad_api.api.v1.advertising_deals.AdvertisingDeals
   :noindex:
   :no-members:

.. _v1-advertising-deals-create-advertising-deals:

create_advertising_deals
------------------------

POST /adsApi/v1/create/advertisingDeals -- CreateAdvertisingDeal

.. automethod:: ad_api.api.v1.advertising_deals.AdvertisingDeals.create_advertising_deals
   :noindex:

.. _v1-advertising-deals-create-sb-advertising-deals:

create_sb_advertising_deals
---------------------------

POST /adsApi/v1/create/advertisingDeals/sb -- SBCreateAdvertisingDeal

.. automethod:: ad_api.api.v1.advertising_deals.AdvertisingDeals.create_sb_advertising_deals
   :noindex:

.. _v1-advertising-deals-delete-sb-advertising-deals:

delete_sb_advertising_deals
---------------------------

POST /adsApi/v1/delete/advertisingDeals/sb -- SBDeleteAdvertisingDeal

.. automethod:: ad_api.api.v1.advertising_deals.AdvertisingDeals.delete_sb_advertising_deals
   :noindex:

.. _v1-advertising-deals-query-advertising-deals:

query_advertising_deals
-----------------------

POST /adsApi/v1/query/advertisingDeals -- QueryAdvertisingDeal

.. automethod:: ad_api.api.v1.advertising_deals.AdvertisingDeals.query_advertising_deals
   :noindex:

.. _v1-advertising-deals-query-sb-advertising-deals:

query_sb_advertising_deals
--------------------------

POST /adsApi/v1/query/advertisingDeals/sb -- SBQueryAdvertisingDeal

.. automethod:: ad_api.api.v1.advertising_deals.AdvertisingDeals.query_sb_advertising_deals
   :noindex:

.. _v1-advertising-deals-update-advertising-deals:

update_advertising_deals
------------------------

POST /adsApi/v1/update/advertisingDeals -- UpdateAdvertisingDeal

.. automethod:: ad_api.api.v1.advertising_deals.AdvertisingDeals.update_advertising_deals
   :noindex:

.. _v1-advertising-deals-update-sb-advertising-deals:

update_sb_advertising_deals
---------------------------

POST /adsApi/v1/update/advertisingDeals/sb -- SBUpdateAdvertisingDeal

.. automethod:: ad_api.api.v1.advertising_deals.AdvertisingDeals.update_sb_advertising_deals
   :noindex:

