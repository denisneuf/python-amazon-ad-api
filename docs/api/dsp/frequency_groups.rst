Frequency groups
================


.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/dsp-frequency-group
    * - **Specification**
      - https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/D16GFMApiFrequencyGroupV1_prod_3p.json

A cap on how often the same person sees an ad, with the entities it applies to.


.. toctree::
    :maxdepth: 1
    :titlesonly:

    dsp_frequency_groups/create_frequency_group
    dsp_frequency_groups/list_frequency_groups
    dsp_frequency_groups/get_frequency_group
    dsp_frequency_groups/update_frequency_group


.. list-table::
    :header-rows: 1
    :widths: 10 30 30 30

    * - Method
      - Endpoint
      - Parameters
      - Python
    * - POST
      - ``/frequencyGroups/v1``
      - body
      - :meth:`ad_api.api.dsp.DspFrequencyGroups.create_frequency_group`
    * - POST
      - ``/frequencyGroups/v1/list``
      - body
      - :meth:`ad_api.api.dsp.DspFrequencyGroups.list_frequency_groups`
    * - GET
      - ``/frequencyGroups/v1/{frequencyGroupId}``
      - ``frequencyGroupId`` (path)
      - :meth:`ad_api.api.dsp.DspFrequencyGroups.get_frequency_group`
    * - PATCH
      - ``/frequencyGroups/v1/{frequencyGroupId}``
      - ``frequencyGroupId`` (path), body
      - :meth:`ad_api.api.dsp.DspFrequencyGroups.update_frequency_group`

.. autoclass:: ad_api.api.dsp.DspFrequencyGroups
    :noindex:

    ### Endpoint map

    Four operations over three paths: the read and the patch share
    ``/frequencyGroups/v1/{frequencyGroupId}``, which is why the vendor tree counts
    this entry once.

    .. list-table::
        :header-rows: 1

       * - Path
         - Method
         - Media type
         - Answer
       * - ``POST /frequencyGroups/v1``
         - ``create_frequency_group``
         - ``application/json``
         - ``201``
       * - ``POST /frequencyGroups/v1/list``
         - ``list_frequency_groups``
         - ``application/json``
         - ``200``
       * - ``GET /frequencyGroups/v1/{frequencyGroupId}``
         - ``get_frequency_group``
         - ``application/json``
         - ``200``
       * - ``PATCH /frequencyGroups/v1/{frequencyGroupId}``
         - ``update_frequency_group``
         - ``application/json``
         - ``204``

    **Three success codes in one family:** ``201`` when it creates, ``200`` when
    it reads, and ``204`` on the patch, which carries **no body at all**. Code
    that prints the payload of the patch will print nothing.

    ### The headers, all optional but the client id

    ``Amazon-Advertising-API-Scope`` and ``Amazon-Ads-AccountId`` are optional
    here, unlike the two families before it, and the **list** also accepts
    ``Amazon-Ads-Manager-AccountId``. The three the client knows are declared,
    and ``selector`` decides which one travels.

    ### Example

    .. code-block:: python

        from ad_api.api import DspFrequencyGroups

        client = DspFrequencyGroups(account='my_account', debug=False)

        created = client.create_frequency_group(body={...})
        rows = client.list_frequency_groups(body={})
        one = client.get_frequency_group('<frequencyGroupId>')
        client.update_frequency_group('<frequencyGroupId>', body={...})