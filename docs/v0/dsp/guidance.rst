.. _dsp-guidance:

.. rst-class:: hide-me

Guidance
========

.. rubric:: DSP Guidance
   :class: fake-h1

.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/dsp-guidance
    * - **Specification**
      - `https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/DSPGuidance_prod_3p.json <https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/DSPGuidance_prod_3p.json>`_
    * - **Class**
      - ``ad_api.api.dsp.guidance.DspGuidance``

.. autoclass:: ad_api.api.dsp.guidance.DspGuidance
   :noindex:
   :no-members:

.. _dsp-guidance-list-ad-group-guidance:

list_ad_group_guidance
----------------------

POST /dsp/v1/guidance/adGroups/list -- listAdGroupGuidanceV1

.. deprecated:: 3.0
   Use ``POST /adsApi/v1/query/recommendations`` instead.

Retrieves a list of dynamically generated guidance based on recommendations present for a list of ad groups specified in the request body. This can include guidance to correct campaign setup errors, address underdelivery or underperformance issues or adopt Amazon-recommended best practices.

.. automethod:: ad_api.api.dsp.guidance.DspGuidance.list_ad_group_guidance
   :noindex:

.. _dsp-guidance-list-advertiser-guidance:

list_advertiser_guidance
------------------------

POST /dsp/v1/guidance/advertisers/list -- listAdvertiserGuidanceV1

.. deprecated:: 3.0
   Use ``POST /adsApi/v1/query/recommendations`` instead.

Retrieves a list of dynamically generated guidance based on recommendations present for a list of advertisers specified in the request body. This can include guidance to correct campaign setup errors, address underdelivery or underperformance issues or adopt Amazon-recommended best practices.

.. automethod:: ad_api.api.dsp.guidance.DspGuidance.list_advertiser_guidance
   :noindex:

.. _dsp-guidance-list-campaign-guidance:

list_campaign_guidance
----------------------

POST /dsp/v1/guidance/campaigns/list -- listCampaignGuidanceV1

.. deprecated:: 3.0
   Use ``POST /adsApi/v1/query/recommendations`` instead.

Retrieves a list of dynamically generated guidance based on recommendations present for a list of campaigns specified in the request body. This can include guidance to correct campaign setup errors, address underdelivery or underperformance issues or adopt Amazon-recommended best practices.

.. automethod:: ad_api.api.dsp.guidance.DspGuidance.list_campaign_guidance
   :noindex: