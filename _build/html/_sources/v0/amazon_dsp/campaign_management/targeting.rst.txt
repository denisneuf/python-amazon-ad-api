Targeting
=========

.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/dsp-universal-targeting
    * - **Specification**
      - https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/AmazonAdsDSPAPITargets-V1_prod_3p.json

The universal targeting of an ad group.

.. toctree::
    :maxdepth: 1
    :titlesonly:

    targeting/create_targets
    targeting/delete_targets
    targeting/delete_targets_by_object
    targeting/list_targets

.. autoclass:: ad_api.api.dsp.DspTargeting
    :noindex:

    ### Endpoint map

    .. list-table::
        :header-rows: 1

       * - Path
         - Method
         - Answer
       * - ``POST /dsp/v1/targets``
         - ``create_targets``
         - ``207``
       * - ``POST /dsp/v1/targets/delete``
         - ``delete_targets``
         - ``207``
       * - ``POST /dsp/v1/targets/deleteByObject``
         - ``delete_targets_by_object``
         - ``207``
       * - ``POST /dsp/v1/targets/list``
         - ``list_targets``
         - ``200``

    ### Notes

    All four are ``POST`` and ``application/json``.

    **All three headers are required**, ``Scope`` included.

    207 on the writes, 200 on the list.

    ### Example

    .. code-block:: python

        from ad_api.api import DspTargeting

        client = DspTargeting(account='my_account', debug=False)

        res = client.create_targets(...)
