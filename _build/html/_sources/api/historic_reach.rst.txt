Historic reach
===============


.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/historic-reach
    * - **Specification**
      - https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/MediaInsightsHub_prod_3p.json

The reach curves Amazon has measured for past campaigns, by geography, month
and channel, plus the reports that bundle them. The third child of
*Media Planning*, after *Plan management* and *Reach and performance
forecasting*.


.. toctree::
    :maxdepth: 1
    :titlesonly:

    historic_reach/list_historical_reach_curves
    historic_reach/list_historical_reach_curve_metadata
    historic_reach/create_historical_reach_curve_report
    historic_reach/get_historical_reach_curve_report
    historic_reach/get_historical_reach_curve_report_status

.. autoclass:: ad_api.api.HistoricReach
    :noindex:

    ### Endpoint map

    .. list-table::
        :header-rows: 1

       * - Path
         - Method
         - Media type
         - Answer
       * - ``POST /mediaPlan/historicalReachCurves/list``
         - ``list_historical_reach_curves``
         - ``vnd.mediaplanhistoricalreachcurves.v1``
         - ``200``
       * - ``POST /mediaPlan/historicalReachCurvesMetadata/list``
         - ``list_historical_reach_curve_metadata``
         - ``vnd.mediaplanhistoricalreachcurves.v1``
         - ``200``
       * - ``POST /mediaPlan/v2/historicalReachCurves``
         - ``create_historical_reach_curve_report``
         - ``application/json``
         - ``200``
       * - ``GET /mediaPlan/v2/historicalReachCurves/{reportId}``
         - ``get_historical_reach_curve_report``
         - ``application/json``
         - ``200``
       * - ``GET /mediaPlan/v2/historicalReachCurves/{reportId}/status``
         - ``get_historical_reach_curve_report_status``
         - ``application/json``
         - ``200``

    Two prefixes and two media types in one family: the lists speak
    ``vnd.mediaplanhistoricalreachcurves.v<n>`` and the reports plain JSON.
    Their errors come back as ``vnd.error.v1+json``, not the same type as the
    body.

    ### The headers

    ``Amazon-Advertising-API-ClientId`` is required. ``Amazon-Ads-AccountId``,
    the DSP advertiser id, and ``Amazon-Advertising-API-Scope`` are optional and
    both are declared, so a DSP caller sends the account id and a profile caller
    the scope. ``selector`` picks one.

    ### ``targeting`` is required, and reads like an access error

    Both lists need a ``targeting`` object, and inside it ``geography``. A body
    without it answers
    ``400 Value null at targeting failed to satisfy constraint``. That reads
    like a permissions problem and is not one: with ``targeting`` the same
    route answers ``200``.

    .. list-table::
        :header-rows: 1

       * - Field
         - Type
         - Meaning
       * - ``targeting.geography``
         - string
         - **Required.** Such as ``ES`` or ``US``.
       * - ``targeting.channels``
         - list
         - Where the ads ran, such as ``STV`` or ``PRIME_VIDEO``.
       * - ``targeting.demographics``
         - list
         - The segments in the curve.
       * - ``targeting.reachType``
         - string
         - ``INDIVIDUALS`` or ``HOUSEHOLDS``.
       * - ``month``
         - string
         - ``MM/YYYY``. Defaults to the most recent month the geography has.
       * - ``maxResults``
         - integer
         - Default 1000, from 1 to 1000.
       * - ``nextToken``
         - string
         - Token from a previous answer.

    ### The answer

    ``historicalReachCurves`` and ``totalResults``. An empty list with
    ``totalResults`` at ``0`` is a valid answer: the geography has no curve for
    that month, which is not the same as a failed call.

    ### Example reading the curves

    .. code-block:: python

        from ad_api.api import HistoricReach

        client = HistoricReach(account='my_account', debug=False)

        res = client.list_historical_reach_curves(body={
            "targeting": {"geography": "ES"},
        })

        print(res.payload["totalResults"])
        for curve in res.payload["historicalReachCurves"]:
            print(curve)

    ### Example for a month, on a DSP account

    .. code-block:: python

        res = client.list_historical_reach_curves(
            body={
                "targeting": {"geography": "US", "reachType": "HOUSEHOLDS"},
                "month": "10/2026",
            },
            selector='account_id',
        )

    ### Example building a report

    The create answers at once with a ``reportId``; the rows are read once the
    status says so.

    .. code-block:: python

        created = client.create_historical_reach_curve_report(body={...})
        report_id = created.payload["reportId"]

        status = client.get_historical_reach_curve_report_status(report_id)
        print(status.payload)

        report = client.get_historical_reach_curve_report(report_id)
