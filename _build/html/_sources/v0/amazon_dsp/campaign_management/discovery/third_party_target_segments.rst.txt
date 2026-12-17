Third-party target segments
===========================

.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/dsp-thirdparty-target-segments
    * - **Specification**
      - https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/Discovery-Third-partyTargetSegments-V1_prod_3p.json

The third-party audience segments a campaign can target.

.. toctree::
    :maxdepth: 1
    :titlesonly:

    third_party_target_segments/list_third_party_target_segments

.. autoclass:: ad_api.api.dsp.DspDiscoveryThirdPartyTargetSegments
    :noindex:

    ### Endpoint map

    .. list-table::
        :header-rows: 1

       * - Path
         - Method
         - Answer
       * - ``POST /dsp/v1/thirdPartyTargetSegments/list``
         - ``list_third_party_target_segments``
         - ``200``

    ### Notes

    Plain ``application/json``.

    **All three headers are required.**

    ### Example

    .. code-block:: python

        from ad_api.api import DspDiscoveryThirdPartyTargetSegments

        client = DspDiscoveryThirdPartyTargetSegments(account='my_account', debug=False)

        res = client.list_third_party_target_segments(...)
