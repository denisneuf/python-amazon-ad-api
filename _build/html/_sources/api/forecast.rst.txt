Reach and performance forecasting
=================================


.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/reach-and-performance-forecasting
    * - **Specification**
      - https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/ReachPlanningService_prod_3p.json

Estimates how many people a plan reaches, and what it does once it runs:
impressions, clicks, and the rest. It is the reach half of *Media Planning*,
next to *Plan management*, and it shares the ``/mediaPlan/v1`` prefix with it.


.. toctree::
    :maxdepth: 1
    :titlesonly:

    forecast/list_reach_forecasts
    forecast/create_reach_forecast
    forecast/create_deduplicated_reach_forecasts
    forecast/generate_performance_forecasts
    forecast/list_reach_forecast_targets

.. autoclass:: ad_api.api.Forecast
    :noindex:

    ### Endpoint map

    .. list-table::
        :header-rows: 1

       * - Path
         - Method
         - Answer
       * - ``POST /mediaPlan/v1/reachForecasts/list``
         - ``list_reach_forecasts``
         - ``200``
       * - ``POST /mediaPlan/v1/reachForecasts``
         - ``create_reach_forecast``
         - ``207``
       * - ``POST /mediaPlan/v1/deduplicatedReachForecasts``
         - ``create_deduplicated_reach_forecasts``
         - ``207``
       * - ``POST /mediaPlan/v1/performanceForecasts``
         - ``generate_performance_forecasts``
         - ``207``
       * - ``POST /mediaPlan/v1/reachForecasts/targets/list``
         - ``list_reach_forecast_targets``
         - ``200``

    The media type is plain ``application/json`` on every route, in the body and
    in the answer. There is no ``vnd`` type and no version to build.

    ### 207, not 200

    The three routes that create work answer **207**, the multi-status code,
    because one request carries several forecasts and each one can succeed or
    fail on its own. A ``200`` there would be a surprise, not a success.

    Only the two ``list`` routes answer ``200``.

    ### The headers

    The contract marks only ``Amazon-Advertising-API-ClientId`` as required and
    leaves ``Amazon-Advertising-API-Scope`` and ``Amazon-Ads-AccountId``
    optional. The scope is what identifies the account in practice, and it is
    the one the client sends.

    ### The bodies

    .. list-table::
        :header-rows: 1

       * - Route
         - Required
         - Optional
       * - ``reachForecasts/list``
         - ``reachForecastIds`` (1 to 100 UUIDs)
         - ``maxResults`` (1–100, default 100), ``nextToken``
       * - ``reachForecasts``
         - ``reachForecasts``
         - ``commonTargets``
       * - ``deduplicatedReachForecasts``
         - ``deduplicatedReachForecasts``
         - —
       * - ``performanceForecasts``
         - ``performanceForecasts``
         - —
       * - ``reachForecasts/targets/list``
         - ``reachForecastId`` (UUID)
         - ``maxResults``, ``nextToken``

    ``reachForecastIds`` is required even when the intent is to list everything:
    an empty body answers ``400 Value null at ``reachForecastIds`` failed to
    satisfy constraint``. The ids are UUIDs, not the numeric ids of the
    campaign APIs.

    ### Deduplicated versus plain

    ``reachForecasts`` measures each forecast on its own.
    ``deduplicatedReachForecasts`` measures a set of them together and
    subtracts the overlap, so the combined reach is not double counted. Same
    question, different total: pick the one that matches the number being
    reported.

    ### An empty answer is normal

    An account with no forecasts answers ``200`` with
    ``{"reachForecasts": []}``. That is the API working: there is nothing to
    list until a create is made first.

    ### Example listing

    .. code-block:: python

        from ad_api.api import Forecast

        client = Forecast(account='my_account', debug=False)

        res = client.list_reach_forecasts(body={
            "reachForecastIds": ["<uuid>"],
            "maxResults": 10,
        })

        for forecast in res.payload["reachForecasts"]:
            print(forecast)

    ### Example creating a forecast

    The answer is ``207``; read each entry, not the status alone.

    .. code-block:: python

        res = client.create_reach_forecast(body={
            "reachForecasts": [{...}],
        })

        print(res.payload)

    ### Example listing its targets

    .. code-block:: python

        res = client.list_reach_forecast_targets(body={
            "reachForecastId": "<uuid>",
            "maxResults": 10,
        })
