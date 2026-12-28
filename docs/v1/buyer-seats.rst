BuyerSeats API
==============

.. list-table::
   :header-rows: 0
   :widths: 32 68

   * - **Vendor docs**
     - https://advertising.amazon.com/API/docs/en-us/api-spec-v1-buyerseats
   * - **Specification (All Ad Products)**
     - `AmazonAdsAPIALLBuyerSeatsContract_prod_3p.json <https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/AmazonAdsAPIALLBuyerSeatsContract_prod_3p.json>`_
   * - **Class**
     - ``ad_api.api.v1.buyer_seats.BuyerSeats``

Buyer seats for advertisers: list and create.

Headers: marked AccountId + Manager, as the contract declares
(both optional, ``Amazon-Ads-ClientId`` required). The contract
spells the manager header ``Amazon-Ads-Manager-AccountId``; the
mark uses the canonical ``Amazon-Advertising-API-Manager-Account``
the client sends, so ``selector=`` decides when the credentials
carry both identifiers. Tested on 2026-12-28 with both
selectors: 401 either way, a permissions answer and not an
identity-header rejection.

.. autoclass:: ad_api.api.v1.buyer_seats.BuyerSeats
   :noindex:
   :no-members:

.. _v1-buyer-seats-list-buyer-seats:

list_buyer_seats
----------------

GET /adsApi/v1/buyerSeats -- ListBuyerSeat

.. automethod:: ad_api.api.v1.buyer_seats.BuyerSeats.list_buyer_seats
   :noindex:

.. _v1-buyer-seats-create-buyer-seats:

create_buyer_seats
------------------

POST /adsApi/v1/create/buyerSeats -- CreateBuyerSeat

.. automethod:: ad_api.api.v1.buyer_seats.BuyerSeats.create_buyer_seats
   :noindex:
