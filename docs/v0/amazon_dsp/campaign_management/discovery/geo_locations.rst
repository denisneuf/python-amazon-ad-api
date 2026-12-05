Geo locations
=============

.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/dsp-discovery-geo
    * - **Specification**
      - https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/DSPDiscovery_prod_3p.json

The geographic targeting of a campaign.

.. toctree::
    :maxdepth: 1
    :titlesonly:

    geo_locations/list_geo_locations

.. autoclass:: ad_api.api.dsp.DspDiscoveryGeoLocations
    :noindex:

    ### Endpoint map

    .. list-table::
        :header-rows: 1

       * - Path
         - Method
         - Answer
       * - ``GET /dsp/geoLocations``
         - ``list_geo_locations``
         - ``200``

    ### Notes

    The only **GET** of Discovery: the filters are query parameters, not a body.

    The path is ``/dsp/geoLocations``, **with no ``v1``**.

    ### Example

    .. code-block:: python

        from ad_api.api import DspDiscoveryGeoLocations

        client = DspDiscoveryGeoLocations(account='my_account', debug=False)

        res = client.list_geo_locations(...)
