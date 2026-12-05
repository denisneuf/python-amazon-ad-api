Frequency Savings Insight
=========================


.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/dsp-freq-insight
    * - **Specification**
      - https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/D16GDspApiActionableInsights_prod_3p.json

How often the same people saw an ad, and what a different frequency cap would
have cost or saved.


.. toctree::
    :maxdepth: 1
    :titlesonly:

    dsp_frequency_insights/list_frequency_distribution_insights
    dsp_frequency_insights/list_frequency_savings_insights


.. list-table::
    :header-rows: 1
    :widths: 10 30 30 30

    * - Method
      - Endpoint
      - Parameters
      - Python
    * - POST
      - ``/dsp/v1/frequencyDistributionInsights/list``
      - ``filters`` (body), ``maxResults``, ``nextToken``
      - :meth:`ad_api.api.dsp.DspFrequencyInsights.list_frequency_distribution_insights`
    * - POST
      - ``/dsp/v1/frequencySavingsInsights/list``
      - ``filters`` (body), ``maxResults``, ``nextToken``
      - :meth:`ad_api.api.dsp.DspFrequencyInsights.list_frequency_savings_insights`

.. autoclass:: ad_api.api.dsp.DspFrequencyInsights
    :noindex:

    ### Endpoint map

    .. list-table::
        :header-rows: 1

       * - Path
         - Method
         - Media type
         - Answer
       * - ``POST /dsp/v1/frequencyDistributionInsights/list``
         - ``list_frequency_distribution_insights``
         - ``vnd.dspFrequencyDistributionInsight.v<n>``
         - ``200``
       * - ``POST /dsp/v1/frequencySavingsInsights/list``
         - ``list_frequency_savings_insights``
         - ``vnd.dspFrequencySavingsInsight.v<n>``
         - ``200``

    **Two routes, two media types.** They are not interchangeable: the
    distribution counts unique users per band, from once to ten or more; the
    savings says what an adjusted cap would have cost.

    Both read, both ``POST`` because the filters travel in the body, and both
    answer ``200``, not the ``207`` its neighbour Performance+ insights uses.

    ### The body

    ``filters`` is **required** on both. ``maxResults`` and ``nextToken`` are
    optional for pagination.

    ### The headers

    ``Amazon-Advertising-API-ClientId``, ``Amazon-Advertising-API-Scope`` and
    ``Amazon-Advertising-AccountId``, all required. The client knows the third as
    ``Amazon-Ads-AccountId`` and that is the one declared, so ``selector`` picks
    between it and the scope.

    ### Example

    .. code-block:: python

        from ad_api.api import DspFrequencyInsights

        client = DspFrequencyInsights(account='my_account', debug=False)

        res = client.list_frequency_distribution_insights(body={
            "filters": {...},
        }, selector='account_id')

        savings = client.list_frequency_savings_insights(body={
            "filters": {...},
        }, selector='account_id')