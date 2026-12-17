Bid adjustments
===============

.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/dsp-bid-adjustments
    * - **Specification**
      - https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/BidAdjustments_prod_3p.json

The bid multipliers applied on top of the base bid.

.. toctree::
    :maxdepth: 1
    :titlesonly:

    bid_adjustments/create_adjustment
    bid_adjustments/list_adjustments
    bid_adjustments/get_adjustment
    bid_adjustments/update_adjustment
    bid_adjustments/delete_adjustment
    bid_adjustments/associate_ad_group
    bid_adjustments/disassociate_ad_group
    bid_adjustments/list_associations

.. autoclass:: ad_api.api.dsp.DspBidAdjustments
    :noindex:

    ### Endpoint map

    .. list-table::
        :header-rows: 1

       * - Path
         - Method
         - Answer
       * - ``POST /dsp/rules/adjustments``
         - ``create_adjustment``
         - ``200``
       * - ``POST /dsp/rules/adjustments/list``
         - ``list_adjustments``
         - ``200``
       * - ``GET /dsp/rules/adjustments/{adjustmentRuleId}``
         - ``get_adjustment``
         - ``200``
       * - ``PATCH /dsp/rules/adjustments/{adjustmentRuleId}``
         - ``update_adjustment``
         - ``202``
       * - ``DELETE /dsp/rules/adjustments/{adjustmentRuleId}``
         - ``delete_adjustment``
         - ``200 (no body)``
       * - ``PUT /dsp/rules/adjustments/{adjustmentRuleId}/associations``
         - ``associate_ad_group``
         - ``202 (no body)``
       * - ``DELETE /dsp/rules/adjustments/{adjustmentRuleId}/associations``
         - ``disassociate_ad_group``
         - ``202 (no body)``
       * - ``POST /dsp/rules/adjustments/{adjustmentRuleId}/associations/list``
         - ``list_associations``
         - ``200``

    ### Notes

    Most methods speak ``vnd.dspbidadjuster``, and the version goes in whole.

    **Three success codes:** 200, 202 and 200 with no body.

    The ``PATCH`` answers 202 in ``application/json``, not the adjuster type.

    ### Example

    .. code-block:: python

        from ad_api.api import DspBidAdjustments

        client = DspBidAdjustments(account='my_account', debug=False)

        res = client.create_adjustment(...)
