Media Planning
==============

Plan management (closed beta), reach and performance forecasting, and
historic reach.

.. list-table::
   :header-rows: 1
   :widths: 28 47 25

   * - Page
     - Description
     - Class
   * - :doc:`Plan management (closed beta) <plan-management>`
     - ``AudienceOpportunitiesV1``, ``AudienceSizesV1``,
       ``BehavioralInsightsV1``, ``BudgetAllocationsV1``,
       ``DemographicInsightsV1``, ``ExportsV1``, ``MarketingGoalsV1``,
       ``MediaPlansV1``, ``PerformanceForecastsV1``,
       ``PlanningItemsV1``, ``TargetsV1``, ``TrafficInsightsV1``.
     - ``ad_api.api.plan_management.MediaPlan``
   * - :doc:`Reach and performance forecasting <reach-and-performance-forecasting>`
     - Forecast deduplication API, Performance Forecasting API, Reach
       Forecasting API.
     - ``ad_api.api.forecast.Forecast``
   * - :doc:`Historic reach <historic-reach>`
     - ``list_historical_reach_curves``,
       ``list_historical_reach_curve_metadata``,
       ``create_historical_reach_curve_report``,
       ``get_historical_reach_curve_report``,
       ``get_historical_reach_curve_report_status``.
     - ``ad_api.api.historic_reach.HistoricReach``

.. toctree::
   :hidden:
   :maxdepth: 2

   Plan management (closed beta) <plan-management>
   Reach and performance forecasting <reach-and-performance-forecasting>
   Historic reach <historic-reach>
