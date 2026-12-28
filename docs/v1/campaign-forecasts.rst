CampaignForecasts API
=====================

.. list-table::
   :header-rows: 0
   :widths: 32 68

   * - **Vendor docs**
     - https://advertising.amazon.com/API/docs/en-us/api-spec-v1-campaignforecasts
   * - **Specification (All Ad Products)**
     - `AmazonAdsAPIALLCampaignForecastsContract_prod_3p.json <https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/AmazonAdsAPIALLCampaignForecastsContract_prod_3p.json>`_
   * - **Class**
     - ``ad_api.api.v1.campaign_forecasts.CampaignForecasts``

Campaign forecasts for Amazon DSP: retrieve.

Headers: marked AccountId only, as the contract declares
(``Amazon-Ads-AccountId`` and ``Amazon-Ads-ClientId`` both
required), so the credentials must carry ``account_id`` and
no ``selector=`` is needed. Tested on 2026-12-28: a business
error for an invented ``campaignId``, so the AccountId-only
mark reaches Amazon's business logic.

.. autoclass:: ad_api.api.v1.campaign_forecasts.CampaignForecasts
   :noindex:
   :no-members:

.. _v1-campaign-forecasts-retrieve-dsp-campaign-forecasts:

retrieve_dsp_campaign_forecasts
-------------------------------

POST /adsApi/v1/retrieve/campaignForecasts/dsp -- DSPRetrieveCampaignForecast

.. automethod:: ad_api.api.v1.campaign_forecasts.CampaignForecasts.retrieve_dsp_campaign_forecasts
   :noindex:
