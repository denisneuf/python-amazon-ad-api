Apps
====

.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/dsp-discovery-apps
    * - **Specification**
      - https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/Discovery-Apps-V1_prod_3p.json

The apps a campaign can target.

.. toctree::
    :maxdepth: 1
    :titlesonly:

    apps/list_apps

.. autoclass:: ad_api.api.dsp.DspDiscoveryApps
    :noindex:

    ### Endpoint map

    .. list-table::
        :header-rows: 1

       * - Path
         - Method
         - Answer
       * - ``POST /dsp/v1/apps/list``
         - ``list_apps``
         - ``200``

    ### Notes

    Plain ``application/json``.

    ``ClientId`` is the only required header: ``Scope`` and ``AccountId`` are optional.

    ### Example

    .. code-block:: python

        from ad_api.api import DspDiscoveryApps

        client = DspDiscoveryApps(account='my_account', debug=False)

        res = client.list_apps(...)
