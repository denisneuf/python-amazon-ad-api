Deal Advertiser Permissions
===========================

.. list-table::
   :header-rows: 0
   :widths: 30 70

   * - Vendor docs
     - `https://advertising.amazon.com/API/docs/en-us/dsp-deals-permissions <https://advertising.amazon.com/API/docs/en-us/dsp-deals-permissions>`_
   * - Specification
     - `https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/DealAdvertiserPermissions_prod_3p.json <https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/DealAdvertiserPermissions_prod_3p.json>`_
   * - **Class**
     - ``ad_api.api.dsp.deal_permissions.DspDealAdvertiserPermissions``

.. autoclass:: ad_api.api.dsp.deal_permissions.DspDealAdvertiserPermissions
   :noindex:
   :no-members:

.. _dsp-deals-perms-delete-permissions:

delete_permissions
------------------

DELETE /dsp/inventory/deals/{dealId}/advertiserPermissions -- DeleteDealAdvertiserPermissionsDspDeals

Deletes advertiser permissions for a deal.

.. automethod:: ad_api.api.dsp.deal_permissions.DspDealAdvertiserPermissions.delete_permissions
   :noindex:

.. _dsp-deals-perms-get-permissions:

get_permissions
---------------

GET /dsp/inventory/deals/{dealId}/advertiserPermissions -- GetDealAdvertiserPermissionsDspDeals

Retrieves the advertiser permissions for a deal.

.. automethod:: ad_api.api.dsp.deal_permissions.DspDealAdvertiserPermissions.get_permissions
   :noindex:

.. _dsp-deals-perms-create-permissions:

create_permissions
------------------

POST /dsp/inventory/deals/{dealId}/advertiserPermissions -- CreateDealAdvertiserPermissionsDspDeals

Creates advertiser permissions for a deal.

.. automethod:: ad_api.api.dsp.deal_permissions.DspDealAdvertiserPermissions.create_permissions
   :noindex:

.. _dsp-deals-perms-list-deal-advertisers:

list_deal_advertisers
---------------------

GET /dsp/inventory/deals/{dealId}/advertiserPermissions/advertiserList -- GetAdvertiserListDspDeals

Retrieves the list of advertisers associated with a deal.

.. automethod:: ad_api.api.dsp.deal_permissions.DspDealAdvertiserPermissions.list_deal_advertisers
   :noindex:

.. _dsp-deals-perms-update-deal-advertisers:

update_deal_advertisers
-----------------------

PUT /dsp/inventory/deals/{dealId}/advertiserPermissions/advertiserList -- UpdateAdvertiserListDspDeals

Updates the list of advertisers associated with a deal.

.. automethod:: ad_api.api.dsp.deal_permissions.DspDealAdvertiserPermissions.update_deal_advertisers
   :noindex:

.. _dsp-deals-perms-list-recommended-advertisers:

list_recommended_advertisers
----------------------------

POST /dsp/inventory/deals/{dealId}/advertiserPermissions/recommendedAdvertiser/list -- ListRecommendedAdvertiserDspDeals

Lists recommended advertisers for a deal.

.. automethod:: ad_api.api.dsp.deal_permissions.DspDealAdvertiserPermissions.list_recommended_advertisers
   :noindex:

.. _dsp-deals-perms-delete-recommended-advertisers:

delete_recommended_advertisers
------------------------------

DELETE /dsp/inventory/deals/{dealId}/advertiserPermissions/recommendedAdvertisers -- DeleteRecommendedAdvertiserListDspDeals

Deletes the recommended advertiser list for a deal.

.. automethod:: ad_api.api.dsp.deal_permissions.DspDealAdvertiserPermissions.delete_recommended_advertisers
   :noindex:

.. _dsp-deals-perms-update-recommended-advertisers:

update_recommended_advertisers
------------------------------

PUT /dsp/inventory/deals/{dealId}/advertiserPermissions/recommendedAdvertisers -- UpdateRecommendedAdvertiserListDspDeals

Updates the recommended advertiser list for a deal.

.. automethod:: ad_api.api.dsp.deal_permissions.DspDealAdvertiserPermissions.update_recommended_advertisers
   :noindex: