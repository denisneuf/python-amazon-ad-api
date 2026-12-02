Locations
=========


.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/locations
    * - **Specification**
      - https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/Locations_prod_3p.json

Cities, states, DMAs, countries and postal codes to target, filtered by id,
name or category.


.. toctree::
    :maxdepth: 1
    :titlesonly:

    locations/list_locations

.. autoclass:: ad_api.api.Locations
    :noindex:

    ### Endpoint map

    .. list-table::
        :header-rows: 1

       * - Path
         - Method
         - Media type
         - Answer
       * - ``POST /locations/list``
         - ``list_locations``
         - ``application/json``
         - ``200``

    Plain ``application/json``, no ``vnd`` type and no version to build.

    ### United States only, and that means two things

    The route lives in the **NA partition**. A US profile has to be called on
    ``advertising-api.amazon.com``; sent to the EU host it answers
    ``400 Profile not found``, because the profile does not exist there.

    And even on the right partition, an **EU profile replies ``200`` with
    ``{"locations": []}``**, since the route only carries data for the United
    States. An empty answer on an EU account is the route working as
    documented, not a broken filter.

    | Profile | Host | Answer |
    | US | NA | ``200`` with locations |
    | US | EU | ``400 Profile not found`` |
    | EU | EU | ``200``, ``locations: []`` |

    ### The body

    ``filters`` is a list, and **in practice it is required**: the contract does
    not mark it, but a body without it answers
    ``400 Value null at ``filters`` failed to satisfy constraint``.

    .. list-table::
        :header-rows: 1

       * - Field
         - Type
         - Meaning
       * - ``field``
         - string
         - ``locationId``, ``name`` or ``category``.
       * - ``values``
         - list
         - What to match. ``name`` is a fuzzy search; ``category`` takes
           ``CITY``, ``STATE``, ``DMA``, ``COUNTRY`` or ``POSTAL_CODE``.

    The filters combine with **AND**: an item must match every filter sent.

    ### The answer

    ``locations``, a list of items with ``locationId``, ``name`` and
    ``category``. There is **no pagination** in the answer, unlike almost every
    other list in this library.

    A ``locationId`` looks like ``amzn1.ad-geo.<id>``.

    ### Example

    .. code-block:: python

        from ad_api.api import Locations

        client = Locations(account='my_us_account', debug=False)

        res = client.list_locations(body={
            "filters": [{"field": "category", "values": ["CITY"]}],
        })

        for row in res.payload["locations"]:
            print(row["locationId"], row["name"])

    ### Example searching by name

    .. code-block:: python

        res = client.list_locations(body={
            "filters": [{"field": "name", "values": ["Wilton"]}],
        })
