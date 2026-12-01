Portfolios
==========

.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/reference/portfolios
    * - **Specification**
      - https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/Portfolios_prod_3p.json

Create, list and edit portfolios, the grouping of campaigns that carries their
own budget. Three routes: ``POST /portfolios/list``, ``POST /portfolios`` and
``PUT /portfolios``, all with media type ``vnd.spPortfolio.v3``. Only the list
answers ``200``; the two writes answer ``207``, a multi-status.

Budget usage has its own page: :doc:`portfolios_budget_usage`.

.. warning::

    **Superseded by the v1 family.** Amazon moved portfolios into the unified
    v1 generation: :doc:`/v1/portfolios` documents ``create/portfolios``,
    ``query/portfolios`` and ``update/portfolios``, available as
    ``ad_api.api.v1.Portfolios``. That family adds budget sharing between the
    campaigns of a portfolio and per-marketplace overrides on a global
    portfolio.

    This v3 module is deprecated. It still matches the contract it was built
    on, but new code should target the v1 routes.

.. warning::

    This replaces :doc:`portfolios`. The version 2 routes answer
    ``404 Method Not Found`` and cannot be reached any more.

.. toctree::
    :maxdepth: 1
    :titlesonly:
    :hidden:

    portfoliosV3/list_portfolios
    portfoliosV3/create_portfolios
    portfoliosV3/edit_portfolios

In the package this generation is the class ``PortfoliosV3``
(``ad_api/api/portfolios_v3.py``). ``Portfolios`` is a different class: the one
in ``ad_api/api/portfolios.py``, which this page does not document.

.. autoclass:: ad_api.api.PortfoliosV3
    :noindex:
    :members: list_portfolios, create_portfolios, edit_portfolios
    :exclude-members: get_budget_usage_for_portfolios

    ### Endpoint map

    .. list-table::
        :header-rows: 1

       * - Path
         - Method
         - Media type
         - Answer
       * - ``POST /portfolios/list``
         - ``list_portfolios``
         - ``vnd.spPortfolio.v3``
         - ``200``
       * - ``POST /portfolios``
         - ``create_portfolios``
         - ``vnd.spPortfolio.v3``
         - ``207``
       * - ``PUT /portfolios``
         - ``edit_portfolios``
         - ``vnd.spPortfolio.v3``
         - ``207``

    ### list_portfolios body

    Every member is optional. An empty object lists the first page.

    .. list-table::
        :header-rows: 1

       * - Field
         - Type
         - Meaning
       * - ``portfolioIdFilter``
         - object
         - Narrow to those ids. Carries ``include``, a list of portfolio ids.
       * - ``nameFilter``
         - object
         - Narrow by name. Carries ``include`` and ``queryTermMatchType``,
           either ``BROAD_MATCH`` or ``EXACT_MATCH``.
       * - ``stateFilter``
         - object
         - Narrow by state. Carries ``include``, a list of states.
       * - ``includeExtendedDataFields``
         - boolean
         - Also return ``creationDateTime``, ``lastUpdateDateTime``,
           ``servingStatus`` and ``statusReasons``.
       * - ``nextToken``
         - string
         - Pagination token taken from a previous answer.

    ### create_portfolios body

    ``portfolios`` is required and holds a list. Each portfolio carries:

    .. list-table::
        :header-rows: 1

       * - Field
         - Type
         - Meaning
       * - ``name``
         - string
         - Required. The portfolio name.
       * - ``state``
         - string
         - Required. The contract lists ``ENABLED`` as the only value.
       * - ``budget.amount``
         - number
         - The budget amount.
       * - ``budget.currencyCode``
         - string
         - Required in practice. One of ``AED``, ``AUD``, ``BRL``, ``CAD``,
           ``CLP``, ``CNY``, ``COP``, ``EGP``, ``EUR``, ``GBP``, ``INR``,
           ``JPY``, ``MXN``, ``NGN``, ``PLN``, ``SAR``, ``SEK``, ``SGD``,
           ``TRY``, ``USD``, ``ZAR``.
       * - ``budget.policy``
         - string
         - ``DATE_RANGE``, ``MONTHLY_RECURRING``, ``NO_CAP`` or ``OTHER``.
       * - ``budget.startDate``
         - string
         - ISO 8601. Required when the policy is ``DATE_RANGE``.
       * - ``budget.endDate``
         - string
         - ISO 8601. Optional under either policy.
       * - ``budgetControls.campaignUnspentBudgetSharing.featureState``
         - string
         - ``ENABLED`` or ``DISABLED``, for sharing unspent campaign budget.

    ### edit_portfolios body

    The same members as above, plus ``portfolioId``, which is required. Only
    ``portfolioId`` is mandatory; the rest updates what it names.

    ### Example listing portfolios

    .. code-block:: python

        from ad_api.api import PortfoliosV3

        client = PortfoliosV3(account='my_account', debug=False)

        res = client.list_portfolios(body={"stateFilter": {"include": ["ENABLED"]}})
        print(res.payload)

    ### Example creating a portfolio

    .. code-block:: python

        from ad_api.api import PortfoliosV3

        client = PortfoliosV3(account='my_account', debug=False)

        res = client.create_portfolios(body={"portfolios": [
            {
                "name": "Apple",
                "state": "ENABLED",
                "budget": {
                    "amount": 100,
                    "currencyCode": "EUR",
                    "policy": "MONTHLY_RECURRING",
                    "startDate": "2022-04-18"
                }
            }
        ]})
        print(res.payload)

    ### Status codes

    .. list-table::
        :header-rows: 1

       * - Status
         - Meaning
       * - ``200``
         - ``list_portfolios`` answered. The other routes do not use it.
       * - ``207``
         - Multi-status, the success code for the two write routes. Read
           ``success`` and ``error``, not the status alone.
       * - ``400``
         - Bad request. The body names the member that failed.
       * - ``401``
         - Unauthorized.
       * - ``403``
         - Access denied.
       * - ``415``
         - Unsupported media type. The versioned type is what routes the call.
       * - ``429``
         - Throttled. Retry later.
       * - ``500``
         - Internal failure.

    ### What the contract leaves unsaid

    The schema pairs ``policy`` with an ``amount`` but never says which policies
    need one. Reading twenty portfolios on a live account settles it:

    .. list-table::
        :header-rows: 1

       * - Policy
         - ``amount`` in the answer
       * - ``NO_CAP``
         - Absent. Nineteen of twenty portfolios carried only ``currencyCode``
           and ``currencyCode`` under ``budget``.
       * - ``DATE_RANGE``
         - Present. The one such portfolio answered ``10.0``.

    So ``NO_CAP`` means no ceiling and no figure. ``currencyCode`` stays,
    because it still describes the account's money.
