DealPreferences API
===================

.. list-table::
   :header-rows: 0
   :widths: 32 68

   * - **Vendor docs**
     - https://advertising.amazon.com/API/docs/en-us/api-spec-v1-dealpreferences
   * - **Specification (All Ad Products)**
     - `AmazonAdsAPIALLDealPreferencesContract_prod_3p.json <https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/AmazonAdsAPIALLDealPreferencesContract_prod_3p.json>`_
   * - **Class**
     - ``ad_api.api.v1.deal_preferences.DealPreferences``

Deal preferences: create and list.

Headers: the contract declares ``Amazon-Ads-AccountId`` and
``Amazon-Ads-ClientId`` as required, with no Scope, so the
routes are marked AccountId only.

.. autoclass:: ad_api.api.v1.deal_preferences.DealPreferences
   :noindex:
   :no-members:

.. _v1-deal-preferences-create:

create_deal_preferences
-----------------------

POST /adsApi/v1/create/dealPreferences -- CreateDealPreference

.. automethod:: ad_api.api.v1.deal_preferences.DealPreferences.create_deal_preferences
   :noindex:

.. _v1-deal-preferences-list:

list_deal_preferences
---------------------

GET /adsApi/v1/dealPreferences -- ListDealPreference

.. automethod:: ad_api.api.v1.deal_preferences.DealPreferences.list_deal_preferences
   :noindex:
