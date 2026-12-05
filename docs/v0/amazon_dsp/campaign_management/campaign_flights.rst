Campaign flights
================

.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/dsp-ad-group-campaign-flights
    * - **Specification**
      - https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/CampaignFlights-V1_prod_3p.json

The flights of a campaign: the windows in which it delivers.

.. toctree::
    :maxdepth: 1
    :titlesonly:

    campaign_flights/create_flights
    campaign_flights/update_flights
    campaign_flights/delete_flights
    campaign_flights/list_flights

.. autoclass:: ad_api.api.dsp.DspCampaignFlights
    :noindex:

    ### Endpoint map

    .. list-table::
        :header-rows: 1

       * - Path
         - Method
         - Answer
       * - ``POST /dsp/v1/campaigns/{campaignId}/flights``
         - ``create_flights``
         - ``204 / 200``
       * - ``PATCH /dsp/v1/campaigns/{campaignId}/flights``
         - ``update_flights``
         - ``204``
       * - ``POST /dsp/v1/campaigns/{campaignId}/flights/delete``
         - ``delete_flights``
         - ``204``
       * - ``POST /dsp/v1/campaigns/{campaignId}/flights/list``
         - ``list_flights``
         - ``200``

    ### Notes

    **204 is the usual answer**, with **no body**, on create, delete and patch. The create can also answer 200.

    The list is a ``POST`` that answers 200.

    Plain ``application/json``.

    ### Example

    .. code-block:: python

        from ad_api.api import DspCampaignFlights

        client = DspCampaignFlights(account='my_account', debug=False)

        res = client.create_flights(...)
