Targetable entities
====================


.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/targetable-entities
    * - **Specification**
      - https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/TargetableEntities_prod_3p.json

The audiences, categories and category audiences an advertiser can target with
a given ad product, plus a route to walk the category tree.


.. toctree::
    :maxdepth: 1
    :titlesonly:

    targetable_entities/list_targetable_entities
    targetable_entities/list_targetable_entity_paths

.. autoclass:: ad_api.api.TargetableEntities
    :noindex:

    ### Endpoint map

    .. list-table::
        :header-rows: 1

       * - Path
         - Method
         - Media type
         - Answer
       * - ``POST /targetableEntities/list``
         - ``list_targetable_entities``
         - ``vnd.Mindreader.TargetableEntitiesResource.v1``
         - ``200``
       * - ``POST /targetableEntities/paths/list``
         - ``list_targetable_entity_paths``
         - ``vnd.Mindreader.TargetableEntitiesResource.v1``
         - ``200``

    Both routes share one media type, and the method takes ``version`` so a
    later ``v2`` needs no code change.

    ### The headers

    ``Amazon-Advertising-API-ClientId`` is required. The contract also lists
    ``Amazon-Advertising-API-Scope`` and ``Amazon-Advertising-AccountId``, with
    no ``-API-`` in the last name, as optional; the scope is what identifies the
    account here.

    ### The locale

    Underscore form, such as ``es_ES``. This family is **not** hyphenated,
    unlike moderation and pre-moderation. Sending ``es-ES`` here is not what
    the contract asks for.

    ### Listing the entities

    .. list-table::
        :header-rows: 1

       * - Field
         - Type
         - Meaning
       * - ``adProduct``
         - string
         - ``SPONSORED_BRANDS``, ``SPONSORED_DISPLAY``, ``SPONSORED_PRODUCTS``
           or ``SPONSORED_TELEVISION``.
       * - ``locale``
         - string
         - ``es_ES`` and the like.
       * - ``maxResults``
         - integer
         - From 1 to 250.
       * - ``nextToken``
         - string
         - Token from a previous answer.
       * - ``parentBrowseNodeIdFilter``
         - list
         - Up to 1000 parent browse node ids.
       * - ``pathsFilter``
         - list of lists
         - Each inner list is one hierarchy, such as
           ``[["Audience Category"]]``.

    Every field is optional on this route.

    Each entity carries ``targetType`` (``AUDIENCE``, ``CONTENT_CATEGORY``,
    ``PRODUCT_CATEGORY`` or ``PRODUCT_CATEGORY_AUDIENCE``), its ``path``, a
    display name and, when it is an audience, ``audienceId`` and the tooltip
    the UI shows.

    ### Walking the tree

    ``/paths/list`` takes ``adProduct`` as **required** and returns the direct
    children of the paths in ``pathsFilter``, up to ten paths of ten levels.

    An entry the marketplace does not have answers ``200`` with
    ``{"paths": [], "totalResults": 0}``. That is not an error, and it is why
    an empty answer needs the locale and the ad product checked before it is
    called a bug.

    ### Example reading the entities

    .. code-block:: python

        from ad_api.api import TargetableEntities

        client = TargetableEntities(account='my_account', debug=False)

        res = client.list_targetable_entities(body={
            "adProduct": "SPONSORED_PRODUCTS",
            "locale": "es_ES",
            "maxResults": 10,
        })

        for row in res.payload["targetableEntities"]:
            print(row["targetType"], " > ".join(row["path"]),
                  row.get("audienceResolved"))

    ### Example walking from a top node

    .. code-block:: python

        res = client.list_targetable_entity_paths(body={
            "adProduct": "SPONSORED_PRODUCTS",
            "locale": "es_ES",
            "pathsFilter": [["Audience Category"]],
        })

        for path in res.payload["paths"]:
            print(" > ".join(path))
