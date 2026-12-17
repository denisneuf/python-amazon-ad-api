Persona builder
===============


.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/persona-builder
    * - **Specification**
      - https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/PersonaBuilderAPI_prod_3p.json

Takes an audience expression, a persona, and returns aggregated insights for
it. An advertiser can save that expression to Amazon DSP as a combined
audience. Five routes, all ``POST`` under ``/insights``.


.. toctree::
    :maxdepth: 1
    :titlesonly:
    :hidden:

    persona_builder/post_banded_size
    persona_builder/post_demographics
    persona_builder/post_prime_video
    persona_builder/post_top_categories_purchased
    persona_builder/post_top_overlapping_audiences

.. autoclass:: ad_api.api.PersonaBuilder
    :noindex:

    .. warning::

        These routes are for **DSP advertisers**. ``advertiserId`` is a Rodeo
        advertiser id, a number, not a profile id and not a UUID. On an account
        with no DSP entity every route stops at
        ``400 AdvertiserId ... Invalid parameter: id must be a number``, so no
        route of this family has answered ``200`` here. Route, headers and media
        types are checked against the contract and the live service.

    ### Endpoint map

    .. list-table::
        :header-rows: 1

       * - Path
         - Method
         - Request type
         - Response type
       * - ``POST /insights/bandedSize``
         - ``post_banded_size``
         - ``vnd.bandedsizeinputexpression.v1``
         - ``vnd.bandedsizeinsights.v1``
       * - ``POST /insights/demographics``
         - ``post_demographics``
         - ``vnd.demographicinputexpressions.v1``
         - ``vnd.demographicinsights.v1``
       * - ``POST /insights/primeVideo``
         - ``post_prime_video``
         - ``vnd.primevideoinputexpressions.v1``
         - ``vnd.primevideoinsights.v1``
       * - ``POST /insights/topCategoriesPurchased``
         - ``post_top_categories_purchased``
         - ``vnd.topcategoriespurchasedinputexpression.v1``
         - ``vnd.topcategoriespurchasedinsights.v1``
       * - ``POST /insights/topOverlappingAudiences``
         - ``post_top_overlapping_audiences``
         - ``vnd.topoverlappingaudiencesinputexpression.v1``
         - ``vnd.topoverlappingaudiencesinsights.v1``

    ### The body

    ``audienceTargetingExpression`` holds ``audiences``: groups of audiences
    joined by an intersection, and the audiences inside a group by a union. Up
    to ten included groups and one excluded, up to five hundred ids per group.

    Every member needs all three fields; leaving any out answers ``400``:

    .. list-table::
        :header-rows: 1

       * - Field
         - Type
         - Meaning
       * - ``audienceId``
         - string
         - From the audiences list.
       * - ``groupId``
         - string
         - A string of yours that groups audiences for this request only.
           Amazon does not store it.
       * - ``negative``
         - boolean
         - ``false`` includes, ``true`` excludes. One state per ``groupId``.

    ``countryCodes`` is optional and takes one ISO alpha-2 code per request. It
    is required when the advertiser has no associated country.

    ### The query

    ``advertiserId`` is required on every route. ``topCategoriesPurchased`` and
    ``topOverlappingAudiences`` also take ``maxResults`` and ``nextToken``.

    ### The headers

    ``Amazon-Advertising-API-Scope`` and ``Amazon-Advertising-API-ClientId``.
    The service resolves the account from the scope; passing a DSP entity where
    a seller profile goes answers ``400 Selected profile type is not agency``
    from the neighbouring ``/dsp`` routes, which is a different header problem.

    ### Example reading the banded size

    .. code-block:: python

        from ad_api.api import PersonaBuilder

        client = PersonaBuilder(account='my_account', debug=False)

        body = {
            "audienceTargetingExpression": {
                "audiences": [
                    {"audienceId": "123", "groupId": "g1", "negative": False},
                ]
            },
        }

        res = client.post_banded_size(advertiserId="456", body=body)
        print(res.payload["estimatedSize"], res.payload["lastUpdatedAt"])

    ### Example reading the overlapping audiences

    .. code-block:: python

        client = PersonaBuilder(account='my_account', debug=False)

        res = client.post_top_overlapping_audiences(
            advertiserId="456", maxResults=10, body=body)
        for row in res.payload["overlappingAudiences"]:
            print(row)
