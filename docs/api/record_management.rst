Record management
=================


.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/data-provider/openapi
    * - **Specification**
      - https://d3a0d0y2hgofx6.cloudfront.net/openapi/en-us/data-provider/openapi.yaml

The metadata of an audience a data provider owns, and the records inside it:
adding and removing users and the audiences they belong to.


.. toctree::
    :maxdepth: 1
    :titlesonly:

    record_management/create_audience_metadata
    record_management/update_audience_metadata
    record_management/get_audience_metadata
    record_management/patch_audience
    record_management/patch_users

.. autoclass:: ad_api.api.RecordManagement
    :noindex:

    ### Endpoint map

    .. list-table::
        :header-rows: 1

       * - Path
         - Method
         - Answer
       * - ``POST /v2/dp/audiencemetadata/``
         - ``create_audience_metadata``
         - ``200``
       * - ``PUT /v2/dp/audiencemetadata/{audienceId}``
         - ``update_audience_metadata``
         - ``200``
       * - ``GET /v2/dp/audiencemetadata/{audienceId}``
         - ``get_audience_metadata``
         - ``200``, ``404``
       * - ``PATCH /v2/dp/audience``
         - ``patch_audience``
         - ``200``
       * - ``PATCH /v2/dp/users``
         - ``patch_users``
         - ``200``

    Plain ``application/json`` throughout, no ``vnd`` type and no version to
    build.

    ### No identity header, on purpose

    The contract lists only ``Authorization``,
    ``Amazon-Advertising-API-ClientId`` and ``Content-Type``. There is no
    ``Scope``, no ``AccountId`` and no manager header, so the methods carry
    ``headers=[]`` and the client sends none of them. The advertiser a record
    belongs to goes **inside the body**.

    ### The audience metadata

    ``POST`` creates it, ``PUT`` replaces it and ``GET`` reads it.
    ``audienceId`` is an integer, an int64, not a UUID.

    An unknown id answers ``404`` with
    ``{"errorType": "NOT_FOUND", "message": "The audienceId is not found",
    "fieldName": "audienceId"}``, which names the field, so it is not mistaken
    for a missing route.

    ### The two patches

    ``PATCH /v2/dp/audience`` takes ``patches``: each entry carries ``op``
    (``add`` or ``remove``), ``path`` shaped
    ``/<recordIdType>-<recordIdValue>/audiences`` and the values.

    ``PATCH /v2/dp/users`` takes ``users``: each one carries ``userId`` as an
    object with ``type`` (``COOKIE``, ``MAID`` or ``EXTERNAL_USER_ID``) and
    ``value``, plus its ``advertiserId`` and audiences.

    **A spelling quirk:** this route writes the client header
    ``Amazon-Advertising-API-ClientID`` with ``ID`` in capitals while its
    siblings use ``ClientId``. Header names are case-insensitive, so it works;
    do not copy the spelling into a case-sensitive place.

    ### Example reading the metadata

    .. code-block:: python

        from ad_api.api import RecordManagement

        client = RecordManagement(account='my_account', debug=False)

        res = client.get_audience_metadata(123)
        print(res.payload)

    ### Example patching an audience

    .. code-block:: python

        res = client.patch_audience(body={
            "patches": [{
                "op": "add",
                "path": "/COOKIE-EMpBAI0GRcK4nBNGpPGg5g/audiences",
                "value": [...],
            }],
        })
