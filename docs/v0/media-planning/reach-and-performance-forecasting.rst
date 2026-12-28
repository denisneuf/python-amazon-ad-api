Reach and performance forecasting
=================================

.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/reach-and-performance-forecasting
    * - **Specification**
      - `https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/ReachPlanningService_prod_3p.json <https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/ReachPlanningService_prod_3p.json>`_
    * - **Class**
      - ``ad_api.api.forecast.Forecast``

.. autoclass:: ad_api.api.forecast.Forecast
   :noindex:
   :no-members:

.. _reach-and-performance-forecasting-rst-forecast-deduplication-api:

Forecast deduplication API
--------------------------

.. _reach-and-performance-forecasting-rst-create-deduplicated-reach-forecasts:

create_deduplicated_reach_forecasts
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

POST /mediaPlan/v1/deduplicatedReachForecasts -- CreateDeduplicatedReachForecastsV1

.. automethod:: ad_api.api.forecast.Forecast.create_deduplicated_reach_forecasts
   :noindex:

.. _reach-and-performance-forecasting-rst-performance-forecasting-api:

Performance Forecasting API
---------------------------

.. _reach-and-performance-forecasting-rst-generate-performance-forecasts:

generate_performance_forecasts
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

POST /mediaPlan/v1/performanceForecasts -- GeneratePerformanceForecastsV1

.. automethod:: ad_api.api.forecast.Forecast.generate_performance_forecasts
   :noindex:

.. _reach-and-performance-forecasting-rst-reach-forecasting-api:

Reach Forecasting API
---------------------

.. _reach-and-performance-forecasting-rst-create-reach-forecast:

create_reach_forecast
~~~~~~~~~~~~~~~~~~~~~

POST /mediaPlan/v1/reachForecasts -- CreateReachForecastsV1

.. automethod:: ad_api.api.forecast.Forecast.create_reach_forecast
   :noindex:

.. _reach-and-performance-forecasting-rst-list-reach-forecasts:

list_reach_forecasts
~~~~~~~~~~~~~~~~~~~~

POST /mediaPlan/v1/reachForecasts/list -- ListReachForecastsV1

.. automethod:: ad_api.api.forecast.Forecast.list_reach_forecasts
   :noindex:

.. _reach-and-performance-forecasting-rst-list-reach-forecast-targets:

list_reach_forecast_targets
~~~~~~~~~~~~~~~~~~~~~~~~~~~

POST /mediaPlan/v1/reachForecasts/targets/list -- ListReachForecastTargetsV1

.. automethod:: ad_api.api.forecast.Forecast.list_reach_forecast_targets
   :noindex:
