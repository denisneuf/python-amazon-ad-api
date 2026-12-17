Combined audiences
==================


.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/dsp-combined-audiences
    * - **Specification**
      - https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/CombinedAudienceAPI_prod_3p.json

Audiences built from other audiences, so one line item can target the
intersection or the union of several.


.. toctree::
    :maxdepth: 1
    :titlesonly:

    dsp_combined_audiences/create_combined_audience
    dsp_combined_audiences/get_combined_audience


.. list-table::
    :header-rows: 1
    :widths: 10 30 30 30

    * - Method
      - Endpoint
      - Parameters
      - Python
    * - POST
      - ``/dsp/audiences/combinedAudiences``
      - ``advertiserId`` (query), body
      - :meth:`ad_api.api.dsp.DspCombinedAudiences.create_combined_audience`
    * - GET
      - ``/dsp/audiences/combinedAudiences/{audienceId}``
      - ``audienceId`` (path), ``advertiserId`` (query)
      - :meth:`ad_api.api.dsp.DspCombinedAudiences.get_combined_audience`

.. autoclass:: ad_api.api.dsp.DspCombinedAudiences
    :noindex:

    ### Endpoint map

    .. list-table::
        :header-rows: 1

       * - Path
         - Method
         - Media type
         - Answer
       * - ``POST /dsp/audiences/combinedAudiences``
         - ``create_combined_audience``
         - ``vnd.createcombinedaudiencerequestbody.v<n>``
         - ``200``
       * - ``GET /dsp/audiences/combinedAudiences/{audienceId}``
         - ``get_combined_audience``
         - ``vnd.getcombinedaudiencedetailsresponse.v<n>``
         - ``200``

    **Three media types for two routes.** The create asks with one type and
    answers with another, and the read answers with a third:

    | Create, body | ``vnd.createcombinedaudiencerequestbody.v<n>`` |
    | Create, answer | ``vnd.createcombinedaudienceresponse.v<n>`` |
    | Read, answer | ``vnd.getcombinedaudiencedetailsresponse.v<n>`` |

    Each method builds its own from ``version``, which defaults to ``1``.

    ### The query, not a header

    ``advertiserId`` travels in the **query string**, required on both routes.
    The headers are only ``Amazon-Advertising-API-ClientId`` and
    ``Amazon-Advertising-API-Scope``, both required: there is no
    ``Amazon-Ads-AccountId`` here, unlike its neighbour Performance+ insights.

    ### Example creating

    .. code-block:: python

        from ad_api.api import DspCombinedAudiences

        client = DspCombinedAudiences(account='my_account', debug=False)

        res = client.create_combined_audience(
            advertiserId='<advertiser id>',
            body={...},
        )

    ### Example reading

    .. code-block:: python

        res = client.get_combined_audience(
            '<audience id>', advertiserId='<advertiser id>')