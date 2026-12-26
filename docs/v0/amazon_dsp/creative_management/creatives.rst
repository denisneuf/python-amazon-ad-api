DSP ad creative
================

.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/sponsored-display/3-0/openapi
    * - **Specification**
      - https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/CreativeManagement_prod_3p.json

The creatives of a DSP advertiser: create, update, preview, and read with their
moderation status.


.. toctree::
    :maxdepth: 1
    :titlesonly:

    creatives/list_creatives
    creatives/create_creatives
    creatives/update_creatives
    creatives/preview_creative
    creatives/list_moderation_creatives

.. autoclass:: ad_api.api.dsp.DspCreatives
    :noindex:

    ### Endpoint map

    .. list-table::
        :header-rows: 1

       * - Path
         - Method
         - Answer
       * - ``GET /sd/creatives``
         - ``list_creatives``
         - ``200``
       * - ``POST /sd/creatives``
         - ``create_creatives``
         - ``207``
       * - ``PUT /sd/creatives``
         - ``update_creatives``
         - ``207``
       * - ``POST /sd/creatives/preview``
         - ``preview_creative``
         - ``200``
       * - ``GET /sd/moderation/creatives``
         - ``list_moderation_creatives``
         - ``200``

    ### The paths are /sd, not /dsp

    The contract reuses the Sponsored Display creative resource, so every path
    starts with ``/sd/creatives``. The product is DSP; the URL is not.

    ### Notes

    Plain ``application/json``, no version.

    Only ``ClientId`` and ``Scope`` are declared: no account id header.

    207 on the create and the update; 200 on the reads and the preview.

    ### Example

    .. code-block:: python

        from ad_api.api import DspCreatives

        client = DspCreatives(account='my_account', debug=False)

        res = client.list_creatives(count=50)
