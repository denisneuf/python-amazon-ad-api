Performance+ insights (beta)
=============================


.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/dsp-campaign-insights
    * - **Specification**
      - https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/D16GDspApiCampaignInsightsV1_prod_3p.json

Performance insights for campaigns and ad groups, in the Performance+ beta:
what a shopper trait, a persona or a targeting tactic did.


.. toctree::
    :maxdepth: 1
    :titlesonly:

    dsp_campaign_insights/get_campaign_insights


.. list-table::
    :header-rows: 1
    :widths: 10 30 30 30

    * - Method
      - Endpoint
      - Parameters
      - Python
    * - POST
      - ``/dsp/v1/campaign/insights``
      - ``requests`` (body)
      - :meth:`ad_api.api.dsp.DspCampaignInsights.get_campaign_insights`

.. autoclass:: ad_api.api.dsp.DspCampaignInsights
    :noindex:

    ### Endpoint map

    .. list-table::
        :header-rows: 1

       * - Path
         - Method
         - Media type
         - Answer
       * - ``POST /dsp/v1/campaign/insights``
         - ``get_campaign_insights``
         - ``vnd.dspDspCampaignInsights.v1``
         - ``207``

    A **POST that reads**: the verb carries the list of ids, nothing is created.
    The success status is **207**, the multi-status code, because each request in
    the body can answer or fail on its own.

    ### The headers

    The contract marks ``Amazon-Advertising-API-ClientId``,
    ``Amazon-Advertising-API-Scope`` and ``Amazon-Advertising-AccountId`` as
    required, and its operation page names ``Amazon-Advertising-AccountId`` as
    the identity parameter. The client knows that header as
    ``Amazon-Ads-AccountId``, and that is the one declared, so a caller chooses
    between it and the scope with ``selector='account_id'`` or
    ``selector='profile_id'``.

    ### The body

    ``requests`` takes one to twenty-five entries:

    .. list-table::
        :header-rows: 1

       * - Field
         - Type
         - Meaning
       * - ``campaignId``
         - string
         - **Required.** The campaign to read.
       * - ``insightType``
         - string
         - **Required.** ``PERFORMANCE_PLUS_SHOPPER_TRAIT``, ``PERSONA`` or
           ``TARGETING_PERFORMANCE``.
       * - ``adGroupId``
         - string
         - Narrow to one ad group.

    ### The answer

    One entry per request, each with its own status. The shapes differ by
    ``insightType``: a shopper trait carries its trait, a persona carries its
    persona, and a targeting performance carries the target and the baseline.

    The route needs the ``campaign_view`` permission.

    ### Example

    .. code-block:: python

        from ad_api.api import DspCampaignInsights

        client = DspCampaignInsights(account='my_account', debug=False)

        res = client.get_campaign_insights(body={
            "requests": [
                {"campaignId": "<id>", "insightType": "PERSONA"},
            ],
        }, selector='account_id')

        print(res.payload)