Hashed records
==============


.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/data-provider/hashed-records
    * - **Specification**
      - https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/HashedRecords_prod_3p.json

Records whose identifiers are already hashed, so a data provider never ships raw
emails or cookies to Amazon.


.. toctree::
    :maxdepth: 1
    :titlesonly:

    hashed_records/post_hashed_records

.. autoclass:: ad_api.api.HashedRecords
    :noindex:

    .. warning::

        This client id cannot call the route: the service answers
        ``403 Client is not allowed to call this API``. The request is correct,
        the permission is missing. Access has to be granted before this family
        answers anything.

    ### Endpoint map

    .. list-table::
        :header-rows: 1

       * - Path
         - Method
         - Media type
         - Answer
       * - ``POST /dp/records/hashed``
         - ``post_hashed_records``
         - ``application/json``
         - ``200``, ``403``

    ### The headers

    The same as its sibling: only ``Authorization``,
    ``Amazon-Advertising-API-ClientId`` and ``Content-Type``. No profile, no
    account. The method carries ``headers=[]``.

    ### Example

    .. code-block:: python

        from ad_api.api import HashedRecords

        client = HashedRecords(account='my_account', debug=False)

        res = client.post_hashed_records(body={...})
