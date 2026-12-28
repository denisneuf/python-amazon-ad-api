AdvertisingDealTargets API
==========================

.. list-table::
   :header-rows: 0
   :widths: 32 68

   * - **Vendor docs**
     - https://advertising.amazon.com/API/docs/en-us/api-spec-v1-advertisingdealtargets
   * - **Specification (All Ad Products)**
     - `AmazonAdsAPIALLAdvertisingDealTargetsContract_prod_3p.json <https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/AmazonAdsAPIALLAdvertisingDealTargetsContract_prod_3p.json>`_
   * - **Class**
     - ``ad_api.api.v1.advertising_deal_targets.AdvertisingDealTargets``

Advertising deal target operations. This entity only exists for
Sponsored Brands: its routes carry the ``/sb`` suffix and its
operationIds the ``SB`` prefix, even in the All Ad Products contract.
The only target type is ``BRANDED_KEYWORD``.

The contract declares ``Amazon-Ads-AccountId`` optional,
``Amazon-Ads-ClientId`` required and
``Amazon-Advertising-API-Scope`` optional. The methods carry no
``headers=`` marking: pass ``account_id`` as a method argument and it
is sent as ``Amazon-Ads-AccountId``.

.. autoclass:: ad_api.api.v1.advertising_deal_targets.AdvertisingDealTargets
   :noindex:
   :no-members:

.. _v1-advertising-deal-targets-create-advertising-deal-targets:

create_advertising_deal_targets
-------------------------------

POST /adsApi/v1/create/advertisingDealTargets/sb -- SBCreateAdvertisingDealTarget

.. automethod:: ad_api.api.v1.advertising_deal_targets.AdvertisingDealTargets.create_advertising_deal_targets
   :noindex:

.. _v1-advertising-deal-targets-delete-advertising-deal-targets:

delete_advertising_deal_targets
-------------------------------

POST /adsApi/v1/delete/advertisingDealTargets/sb -- SBDeleteAdvertisingDealTarget

.. automethod:: ad_api.api.v1.advertising_deal_targets.AdvertisingDealTargets.delete_advertising_deal_targets
   :noindex:

.. _v1-advertising-deal-targets-query-advertising-deal-targets:

query_advertising_deal_targets
------------------------------

POST /adsApi/v1/query/advertisingDealTargets/sb -- SBQueryAdvertisingDealTarget

.. automethod:: ad_api.api.v1.advertising_deal_targets.AdvertisingDealTargets.query_advertising_deal_targets
   :noindex:
