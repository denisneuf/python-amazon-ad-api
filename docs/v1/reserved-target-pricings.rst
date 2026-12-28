ReservedTargetPricings API
==========================

.. list-table::
   :header-rows: 0
   :widths: 32 68

   * - **Vendor docs**
     - https://advertising.amazon.com/API/docs/en-us/api-spec-v1-reservedtargetpricings
   * - **Specification (All Ad Products)**
     - `AmazonAdsAPIALLReservedTargetPricingsContract_prod_3p.json <https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/AmazonAdsAPIALLReservedTargetPricingsContract_prod_3p.json>`_
   * - **Class**
     - ``ad_api.api.v1.reserved_target_pricings.ReservedTargetPricings``

Reserved target pricings: create.

Headers: marked Scope + AccountId, as the contract declares
``Amazon-Ads-AccountId`` and ``Amazon-Advertising-API-Scope``
as optional, with ``Amazon-Ads-ClientId`` required;
``selector=`` picks which identifier travels. No group test
is recorded yet.

.. autoclass:: ad_api.api.v1.reserved_target_pricings.ReservedTargetPricings
   :noindex:
   :no-members:

.. _v1-reserved-target-pricings-create-reserved-target-pricings:

create_reserved_target_pricings
-------------------------------

POST /adsApi/v1/create/reservedTargetPricings/sb -- SBAdsApiv1CreateReservedTargetPricing

.. automethod:: ad_api.api.v1.reserved_target_pricings.ReservedTargetPricings.create_reserved_target_pricings
   :noindex:
