KeywordReservationValidations API
=================================

.. list-table::
   :header-rows: 0
   :widths: 32 68

   * - **Vendor docs**
     - https://advertising.amazon.com/API/docs/en-us/api-spec-v1-keywordreservationvalidations
   * - **Specification (All Ad Products)**
     - `AmazonAdsAPIALLKeywordReservationValidationsContract_prod_3p.json <https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/AmazonAdsAPIALLKeywordReservationValidationsContract_prod_3p.json>`_
   * - **Class**
     - ``ad_api.api.v1.keyword_reservation_validations.KeywordReservationValidations``

Keyword reservation validations: create.

Headers: marked Scope + AccountId, as the contract declares
``Amazon-Ads-AccountId`` and ``Amazon-Advertising-API-Scope``
as optional, with ``Amazon-Ads-ClientId`` required;
``selector=`` picks which identifier travels. No group test
is recorded yet.

.. autoclass:: ad_api.api.v1.keyword_reservation_validations.KeywordReservationValidations
   :noindex:
   :no-members:

.. _v1-keyword-reservation-validations-create-keyword-reservation-validations:

create_keyword_reservation_validations
--------------------------------------

POST /adsApi/v1/create/keywordReservationValidations/sb -- SBCreateKeywordReservationValidation

.. automethod:: ad_api.api.v1.keyword_reservation_validations.KeywordReservationValidations.create_keyword_reservation_validations
   :noindex:
