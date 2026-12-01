Partner Opportunities
=====================

.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/partner-opportunities
    * - **Specification**
      - https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/PartnerOpportunities_prod_3p.json

Opportunities are actionable insights for partners, aimed at the advertisers they
manage. Five routes under ``/partnerOpportunities``, all of them identifying the
caller with ``Amazon-Advertising-API-Manager-Account``, the header the client
already sends from ``manager_account_id``.


.. toctree::
    :maxdepth: 1
    :titlesonly:
    :hidden:

    partner_opportunities/list_opportunities
    partner_opportunities/summarize_opportunities
    partner_opportunities/apply_opportunity
    partner_opportunities/get_application_status
    partner_opportunities/get_opportunity_file

.. autoclass:: ad_api.api.PartnerOpportunities
    :noindex:

    .. warning::

        The two read routes answer **403 "Partner account not recognized"** on an
        advertiser account. The family is for partners; an advertiser has no
        access. Code follows the contract, checked offline route by route, but no
        route of this family has answered 200 here.

    ### Endpoint map

    .. list-table::
        :header-rows: 1

       * - Path
         - Method
         - Media type
         - Answer
       * - ``GET /partnerOpportunities``
         - ``list_opportunities``
         - ``vnd.partneropportunity.v<n>``
         - ``200``
       * - ``GET /partnerOpportunities/summary``
         - ``summarize_opportunities``
         - ``vnd.partneropportunity.v<n>`` (v1.1 on)
         - ``200``
       * - ``POST /partnerOpportunities/{id}/apply``
         - ``apply_opportunity``
         - ``vnd.partneropportunity.v<n>``
         - ``202``
       * - ``POST /partnerOpportunities/{id}/applicationStatus``
         - ``get_application_status``
         - ``vnd.partneropportunity.v<n>``
         - ``200``
       * - ``GET /partnerOpportunities/{id}/file``
         - ``get_opportunity_file``
         - ``vnd.partneropportunity.v<n>``
         - ``307``

    ### The versions

    The contract publishes three: ``v1``, ``v1.1`` and ``v1.2``. The media type is
    built from the ``version`` argument, which defaults to 1. ``summary`` is
    **supported only from v1.1 on**: call it with ``version=1.1`` or higher.

    ### Filters on the list

    .. list-table::
        :header-rows: 1

       * - Parameter
         - Kind
         - Effect
       * - ``maxResults``
         - query
         - Page size.
       * - ``nextToken``
         - query
         - Token from a previous answer.
       * - ``locale``
         - query
         - Such as ``en_US``; see the Locale enum.
       * - ``retrieveTranslationKeys``
         - query
         - Also return translation keys.
       * - ``advertiserId``
         - query
         - Narrow to one advertiser.
       * - ``profileId``
         - query
         - Narrow to one profile.
       * - ``audience``
         - query
         - ``PARTNER``, ``PARTNER_MANAGED_ADVERTISERS`` or
           ``PARTNER_MANAGED_AD_BUSINESS``.
       * - ``objectiveType``
         - query
         - Filter by objective.
       * - ``product``
         - query
         - Filter by product.

    ### Answer of the list

    .. list-table::
        :header-rows: 1

       * - Field
         - Type
         - Meaning
       * - ``opportunities``
         - array
         - Each is a ``PartnerOpportunitiesOpportunityV1``.
       * - ``totalResults``
         - number
         - All the opportunities the filter matches.
       * - ``nextToken``, ``prevToken``
         - string
         - Pagination.
       * - ``firstToken``, ``lastToken``
         - string
         - The window the page covers.

    ### One opportunity

    | ``partnerOpportunityId``, ``audience``, ``product``, ``objectiveType``
    | ``callToAction``, ``description``, ``createdDate``
    | ``dataMetadata`` (row count and file details), ``dataUrl`` (the CSV link)
    | ``freshnessContext`` (publication and last meaningful change)

    ``dataUrl`` and ``file`` give the same file: the route answers a 307 to a
    presigned URL that **expires in fifteen minutes**, so fetch it before storing
    the link.

    ### The body of apply and applicationStatus

    Both take the same five members, and the contract says they come from the
    opportunity data file:

    .. list-table::
        :header-rows: 1

       * - Field
         - Type
         - Meaning
       * - ``advertiserType``
         - string
         - ``SELLER`` or ``VENDOR``.
       * - ``encryptedAdvertiserId``
         - string
         - As it appears in the file.
       * - ``entityId``
         - string
         - The entity to apply to.
       * - ``marketplace``
         - string
         - Plain text marketplace, such as ``ES`` or ``US``. The enum carries
           both ``UK`` and ``GB``.
       * - ``recommendationIds``
         - array
         - The recommendations to apply or to read back.

    ``apply`` is **asynchronous**: 202, and the result is read with
    ``applicationStatus``. Each status entry carries ``campaignId``,
    ``recommendationId`` and a ``status`` of ``FAILED``, ``IN_PROGRESS``,
    ``PUBLISHED``, ``REJECTED`` or ``SUCCESS``.

    ### Example reading the list

    .. code-block:: python

        from ad_api.api import PartnerOpportunities

        client = PartnerOpportunities(account='my_account', debug=False)

        res = client.list_opportunities(selector='manager_account_id', maxResults=10)
        payload = res.payload

        print(payload["totalResults"], payload["nextToken"])
        for o in payload["opportunities"]:
            print(o["partnerOpportunityId"], o["audience"], o["description"])

    ### Example reading the summary

    Only from v1.1 on.

    .. code-block:: python

        client = PartnerOpportunities(account='my_account', debug=False)

        res = client.summarize_opportunities(version=1.1, selector='manager_account_id')
        print(res.payload["opportunitiesCount"],
              res.payload["opportunitiesWithDataCount"])

    ### Example applying recommendations

    The members come from the opportunity data file, row by row.

    .. code-block:: python

        client = PartnerOpportunities(account='my_account', debug=False)

        client.apply_opportunity(
            "partner-opportunity-id",
            selector='manager_account_id',
            body={
                "advertiserType": "SELLER",
                "encryptedAdvertiserId": "...",
                "entityId": "...",
                "marketplace": "ES",
                "recommendationIds": ["..."],
            },
        )

        status = client.get_application_status(
            "partner-opportunity-id",
            selector='manager_account_id',
            body={...},          # the same body
        )
        for entry in status.payload["statuses"]:
            print(entry["campaignId"], entry["recommendationId"], entry["status"])
