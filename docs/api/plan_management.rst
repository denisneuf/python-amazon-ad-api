Plan management (closed beta)
==============================


.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/plan-management
    * - **Specification**
      - https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/MediaPlanningAPI_prod_3p.json

Builds a media plan piece by piece: the marketing goal, the planning items, the
targets, the budget and the audiences it will use, then exports it.
**Closed beta**: the routes exist and answer, but only to accounts inside the
beta.


.. toctree::
    :maxdepth: 1
    :titlesonly:

    plan_management/list_media_plans
    plan_management/get_media_plan
    plan_management/create_media_plan
    plan_management/update_media_plan
    plan_management/delete_media_plans
    plan_management/list_planning_items
    plan_management/get_planning_item
    plan_management/create_planning_item
    plan_management/update_planning_item
    plan_management/delete_planning_items
    plan_management/list_targets
    plan_management/get_target
    plan_management/create_target
    plan_management/update_target
    plan_management/delete_targets
    plan_management/list_marketing_goals
    plan_management/get_marketing_goal
    plan_management/create_marketing_goal
    plan_management/update_marketing_goal
    plan_management/delete_marketing_goals
    plan_management/list_audience_opportunities
    plan_management/get_audience_opportunity
    plan_management/create_audience_opportunity
    plan_management/update_audience_opportunity
    plan_management/delete_audience_opportunities
    plan_management/list_budget_allocations
    plan_management/get_budget_allocation
    plan_management/create_budget_allocation
    plan_management/update_budget_allocation
    plan_management/delete_budget_allocations
    plan_management/list_audience_sizes
    plan_management/get_audience_size
    plan_management/list_behavioral_insights
    plan_management/get_behavioral_insight
    plan_management/list_demographic_insights
    plan_management/get_demographic_insight
    plan_management/list_traffic_insights
    plan_management/get_traffic_insight
    plan_management/list_performance_forecasts
    plan_management/get_performance_forecast
    plan_management/export_media_plans
.. autoclass:: ad_api.api.MediaPlan
    :noindex:

    .. warning::

        **Closed beta, and this account is not in it.** Every route answers
        ``401 Unauthorized exception while handling 3P Request: Unauthorized``.
        That is access, not a broken request: the routes, the media type and the
        headers are the ones the contract declares, checked route by route.

    ### Endpoint map

    Thirty-five routes, all under ``/mediaPlan/v1``, plain
    ``application/json`` in body and answer.

    Six resources carry a full CRUD. Each one has ``POST`` to create, ``PUT`` to
    update on the **same path**, ``POST .../delete`` to delete, ``POST .../list``
    and ``GET .../{id}``:

    .. list-table::
        :header-rows: 1

       * - Resource
         - Methods
       * - ``mediaPlans``
         - ``list_media_plans``, ``get_media_plan``, ``create_media_plan``,
           ``update_media_plan``, ``delete_media_plans``
       * - ``planningItems``
         - ``list_planning_items``, ``get_planning_item``, ``create_planning_item``,
           ``update_planning_item``, ``delete_planning_items``
       * - ``targets``
         - ``list_targets``, ``get_target``, ``create_target``, ``update_target``,
           ``delete_targets``
       * - ``marketingGoals``
         - ``list_marketing_goals``, ``get_marketing_goal``,
           ``create_marketing_goal``, ``update_marketing_goal``,
           ``delete_marketing_goals``
       * - ``audienceOpportunities``
         - ``list_audience_opportunities``, ``get_audience_opportunity``,
           ``create_audience_opportunity``, ``update_audience_opportunity``,
           ``delete_audience_opportunities``
       * - ``budgetAllocations``
         - ``list_budget_allocations``, ``get_budget_allocation``,
           ``create_budget_allocation``, ``update_budget_allocation``,
           ``delete_budget_allocations``

    Five are read only, with ``list`` and ``get``: ``audienceSizes``,
    ``behavioralInsights``, ``demographicInsights``, ``trafficInsights`` and
    ``performanceForecasts``.

    And ``export_media_plans`` on ``POST /mediaPlan/v1/exports/mediaPlans``.

    ### Two shapes that surprise

    **Delete is a POST.** ``POST /mediaPlan/v1/mediaPlans/delete``, not an HTTP
    ``DELETE``. The verb on the wire says nothing about what happens: the body
    decides which entries go.

    **Create and update share a path.** ``POST`` and ``PUT`` on
    ``/mediaPlan/v1/mediaPlans`` are two different operations on the same URL.
    They are two methods here, not one with a flag.

    ### The headers

    The contract lists five and marks none required:
    ``Amazon-Ads-AccountId`` (the DSP advertiser id),
    ``Amazon-Ads-Manager-AccountId``, ``Amazon-Advertising-API-ClientId``,
    ``Amazon-Advertising-API-Scope`` and ``editToken``.

    The three identity headers the client knows are declared, and ``selector``
    decides which one travels: ``profile_id`` (the default), ``account_id`` or
    ``manager_account_id``. ``edit_token`` is the odd one: it is not an
    identity, so the methods take it as an argument and put it in the header
    themselves.

    ### Example reading plans

    .. code-block:: python

        from ad_api.api import MediaPlan

        client = MediaPlan(account='my_account', debug=False)

        res = client.list_media_plans(body={})
        for plan in res.payload:
            print(plan)

    ### Example on a DSP account, and with an edit token

    .. code-block:: python

        res = client.list_media_plans(body={}, selector='account_id')

        res = client.update_media_plan(
            body={...}, edit_token='<token from a previous read>')

    ### Example deleting

    .. code-block:: python

        client.delete_media_plans(body={'mediaPlanIds': ['<id>']})
