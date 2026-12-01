Campaign diagnostics
====================


.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/campaign-diagnostics
    * - **Specification**
      - https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/Diagnostics_prod_3p.json

Returns the issues that affect a set of campaigns: what is blocking them and
how bad it is. One route, ``POST /diagnostics/campaigns/issues``.


.. toctree::
    :maxdepth: 1
    :titlesonly:
    :hidden:

    campaign_diagnostics/post_campaign_issues

.. autoclass:: ad_api.api.CampaignDiagnostics
    :noindex:

    .. warning::

        **Deprecated.** Amazon retired the family on 1 December 2025 and stopped
        onboarding new callers on 20 June 2025. A live call answers ``401``:

        .. code-block:: text

            {"errorMessage": "The Campaign Diagnostics API has been deprecated and new callers are not allowed to onboard. See https://advertising.amazon.com/API/docs/en-us/release-notes/deprecations#deprecation-of-campaign-diagnostics-apis"}

        The ``401`` is onboarding being closed, not a broken request: the route,
        the media type and the headers are the ones the contract declares, and
        they were checked against the live service. Accounts already onboarded
        before the cut-off keep their access.

    ### Endpoint map

    .. list-table::
        :header-rows: 1

       * - Path
         - Method
         - Media type
         - Answer
       * - ``POST /diagnostics/campaigns/issues``
         - ``post_campaign_issues``
         - ``vnd.campaigndiagnosticsissues.v1``
         - ``207``

    The success status is **207**, not 200: the body can carry answers for some
    campaigns and ``errorsList`` for the rest in the same reply.

    ### The body

    .. list-table::
        :header-rows: 1

       * - Field
         - Type
         - Meaning
       * - ``campaignIdsList``
         - list
         - One to fifty campaign identifiers. **Required.**
       * - ``includeOnlyActive``
         - bool
         - Enabled entities only. Default ``false``, which returns enabled and
           paused.
       * - ``issueTypeFilter``
         - list
         - Up to three issue types. By default every type is returned.
       * - ``severityFilter``
         - list
         - Keep only ``CRITICAL`` or ``WARNING`` issues.
       * - ``locale``
         - str
         - Language of the messages. ``en_US`` by default.
       * - ``maxIssuesPerCampaign``
         - int
         - Default 100, maximum 1000.
       * - ``nextToken``
         - str
         - Token from a previous answer.

    ### The answer

    | ``campaignDiagnosticsList``: one entry per campaign, with ``campaignId``
    |   and ``issuesList``.
    | ``errorsList``: the errors of the request itself.
    | ``nextToken``: pagination.

    Each issue carries ``severity`` (``CRITICAL`` or ``WARNING``), its type, a
    description and an ``impact`` block naming the entity affected (``ASIN`` or
    ``SKU``), how many ads it hits and, for a SKU, the ASIN behind it.

    ### The headers

    ``Amazon-Advertising-API-Scope`` and ``Amazon-Advertising-API-ClientId``, as
    the contract declares.

    ### Example

    .. code-block:: python

        from ad_api.api import CampaignDiagnostics

        client = CampaignDiagnostics(account='my_account', debug=False)

        res = client.post_campaign_issues(body={
            "campaignIdsList": ["1234567890"],
            "includeOnlyActive": True,
            "severityFilter": ["CRITICAL"],
            "locale": "es_ES",
        })

        for campaign in res.payload["campaignDiagnosticsList"]:
            for issue in campaign["issuesList"]:
                print(campaign["campaignId"], issue["severity"], issue["description"])
