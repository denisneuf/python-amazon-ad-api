Target KPI recommendations
==========================

.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/target-kpi-recommendations
    * - **Specification**
      - https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/GoalSeekingBidderTargetKPIRecommendation_prod_3p.json

The bid and budget Amazon recommends for a KPI target.

.. toctree::
    :maxdepth: 1
    :titlesonly:

    target_kpi_recommendations/get_target_kpi_recommendations

.. autoclass:: ad_api.api.dsp.DspTargetKpiRecommendations
    :noindex:

    ### Endpoint map

    .. list-table::
        :header-rows: 1

       * - Path
         - Method
         - Answer
       * - ``POST /dsp/campaigns/targetKpi/recommendations``
         - ``get_target_kpi_recommendations``
         - ``200``

    ### Notes

    The request is ``vnd.gsbtargetkpirecommendation`` and **the answer is ``vnd.spinitialbudgetrecommendation``**: two different names.

    The version is **3.4**, the default here.

    Only ``ClientId`` and ``Scope``: **no account id**.

    ### Example

    .. code-block:: python

        from ad_api.api import DspTargetKpiRecommendations

        client = DspTargetKpiRecommendations(account='my_account', debug=False)

        res = client.get_target_kpi_recommendations(...)
