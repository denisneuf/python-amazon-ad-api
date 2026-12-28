Campaigns API
=============

.. list-table::
   :header-rows: 0
   :widths: 32 68

   * - **Vendor docs**
     - https://advertising.amazon.com/API/docs/en-us/api-spec-v1-campaigns
   * - **Specification (All Ad Products)**
     - `AmazonAdsAPIALLCampaignsContract_prod_3p.json <https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/AmazonAdsAPIALLCampaignsContract_prod_3p.json>`_
   * - **Specification (Sponsored Products)**
     - `AmazonAdsAPISPCampaignsContract_prod_3p.json <https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/AmazonAdsAPISPCampaignsContract_prod_3p.json>`_
   * - **Specification (SP Global)**
     - `AmazonAdsAPISPGLOBALCampaignsContract_prod_3p.json <https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/AmazonAdsAPISPGLOBALCampaignsContract_prod_3p.json>`_
   * - **Specification (Sponsored Brands)**
     - `AmazonAdsAPISBCampaignsContract_prod_3p.json <https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/AmazonAdsAPISBCampaignsContract_prod_3p.json>`_
   * - **Specification (Amazon DSP)**
     - `AmazonAdsAPIDSPCampaignsContract_prod_3p.json <https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/AmazonAdsAPIDSPCampaignsContract_prod_3p.json>`_
   * - **Specification (Sponsored Television)**
     - `AmazonAdsAPISTCampaignsContract_prod_3p.json <https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/AmazonAdsAPISTCampaignsContract_prod_3p.json>`_
   * - **Specification (Sponsored Display)**
     - `AmazonAdsAPISDCampaignsContract_prod_3p.json <https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/AmazonAdsAPISDCampaignsContract_prod_3p.json>`_
   * - **Class**
     - ``ad_api.api.v1.campaigns.Campaigns``

Campaign operations across ad products; the product is selected in
the request body via ``adProductFilter`` on query and ``adProduct``
on create.

Headers: marked Scope + AccountId, as the All Ad Products contract
declares (both optional, ``Amazon-Ads-ClientId`` required), so
``selector=`` decides when the credentials carry both identifiers:
``selector='profile_id'`` for one marketplace,
``selector='account_id'`` for all marketplaces. Tested on
2026-12-28 with an account carrying profile, account and manager
identifiers: the query answered 200 with the Scope selector and 400
"Multi marketplace query requests only support query by primary
resource id" with the AccountId selector, so the selector reaches
the client and Amazon rejects the multi-marketplace query.

The Amazon DSP and Sponsored Television contracts have no delete
operation: they declare only create, query and update. The SP
Global and Amazon DSP contracts require ``Amazon-Ads-AccountId``
and ``Amazon-Ads-ClientId`` and declare no Scope; the Sponsored
Television contract declares both identifiers as optional on
create and only ``Amazon-Ads-ClientId`` on query and update.

.. autoclass:: ad_api.api.v1.campaigns.Campaigns
   :noindex:
   :no-members:

.. _v1-campaigns-create-campaigns:

create_campaigns
----------------

POST /adsApi/v1/create/campaigns -- CreateCampaign

.. automethod:: ad_api.api.v1.campaigns.Campaigns.create_campaigns
   :noindex:

.. _v1-campaigns-delete-campaigns:

delete_campaigns
----------------

POST /adsApi/v1/delete/campaigns -- DeleteCampaign

.. automethod:: ad_api.api.v1.campaigns.Campaigns.delete_campaigns
   :noindex:

.. _v1-campaigns-query-campaigns:

query_campaigns
---------------

POST /adsApi/v1/query/campaigns -- QueryCampaign

.. automethod:: ad_api.api.v1.campaigns.Campaigns.query_campaigns
   :noindex:

.. _v1-campaigns-update-campaigns:

update_campaigns
----------------

POST /adsApi/v1/update/campaigns -- UpdateCampaign

.. automethod:: ad_api.api.v1.campaigns.Campaigns.update_campaigns
   :noindex:
