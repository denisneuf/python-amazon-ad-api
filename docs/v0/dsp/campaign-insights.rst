.. rst-class:: hide-me

Performance+ insights (beta)
=============================

.. rubric:: DSP Campaign Insights (beta)
   :class: fake-h1

.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/dsp-campaign-insights
    * - **Specification**
      - `https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/D16GDspApiCampaignInsightsV1_prod_3p.json <https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/D16GDspApiCampaignInsightsV1_prod_3p.json>`_
    * - **Class**
      - ``ad_api.api.dsp.campaign_insights.DspCampaignInsights``

.. autoclass:: ad_api.api.dsp.campaign_insights.DspCampaignInsights
   :noindex:
   :no-members:

.. _dsp-campaign-insights-get:

get_campaign_insights
---------------------

POST /dsp/v1/campaign/insights -- GetDspCampaignInsightsV1

Retrieves Performance+ campaign and ad group insights (beta). Uses ``application/vnd.dspDspCampaignInsights.v{version}+json`` media type. Returns **207** multi-status (each request succeeds/fails independently).

.. automethod:: ad_api.api.dsp.campaign_insights.DspCampaignInsights.get_campaign_insights
   :noindex: