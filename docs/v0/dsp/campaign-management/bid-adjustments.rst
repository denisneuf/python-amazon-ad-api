Bid Adjustments
===============

.. list-table::
   :header-rows: 0
   :widths: 30 70

   * - Vendor docs
     - `https://advertising.amazon.com/API/docs/en-us/dsp-bid-adjustments#tag/Bid-Adjustments <https://advertising.amazon.com/API/docs/en-us/dsp-bid-adjustments#tag/Bid-Adjustments>`_
   * - Specification
     - `https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/BidAdjustments_prod_3p.json <https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/BidAdjustments_prod_3p.json>`_
   * - **Class**
     - ``ad_api.api.dsp.bid_adjustments.DspBidAdjustments``

.. autoclass:: ad_api.api.dsp.bid_adjustments.DspBidAdjustments
   :noindex:
   :no-members:

.. _dsp-bid-adj-create:

create_adjustment
-----------------

POST /dsp/rules/adjustments -- CreateBidAdjustmentRule

.. automethod:: ad_api.api.dsp.bid_adjustments.DspBidAdjustments.create_adjustment
   :noindex:

.. _dsp-bid-adj-list:

list_adjustments
----------------

POST /dsp/rules/adjustments/list -- ListBidAdjustmentRules

.. automethod:: ad_api.api.dsp.bid_adjustments.DspBidAdjustments.list_adjustments
   :noindex:

.. _dsp-bid-adj-get:

get_adjustment
--------------

GET /dsp/rules/adjustments/{adjustmentRuleId} -- GetBidAdjustmentRule

.. automethod:: ad_api.api.dsp.bid_adjustments.DspBidAdjustments.get_adjustment
   :noindex:

.. _dsp-bid-adj-update:

update_adjustment
-----------------

PATCH /dsp/rules/adjustments/{adjustmentRuleId} -- UpdateBidAdjustmentRule

.. automethod:: ad_api.api.dsp.bid_adjustments.DspBidAdjustments.update_adjustment
   :noindex:

.. _dsp-bid-adj-delete:

delete_adjustment
-----------------

DELETE /dsp/rules/adjustments/{adjustmentRuleId} -- DeleteBidAdjustmentRule

.. automethod:: ad_api.api.dsp.bid_adjustments.DspBidAdjustments.delete_adjustment
   :noindex:

.. _dsp-bid-adj-associate:

associate_ad_group
------------------

PUT /dsp/rules/adjustments/{adjustmentRuleId}/associations -- CreateBidAdjustmentRuleAssociation

.. automethod:: ad_api.api.dsp.bid_adjustments.DspBidAdjustments.associate_ad_group
   :noindex:

.. _dsp-bid-adj-disassociate:

disassociate_ad_group
---------------------

DELETE /dsp/rules/adjustments/{adjustmentRuleId}/associations -- DeleteBidAdjustmentRuleAssociation

.. automethod:: ad_api.api.dsp.bid_adjustments.DspBidAdjustments.disassociate_ad_group
   :noindex:

.. _dsp-bid-adj-list-assoc:

list_associations
-----------------

POST /dsp/rules/adjustments/{adjustmentRuleId}/associations/list -- GetBidAdjustmentRuleAssociations

.. automethod:: ad_api.api.dsp.bid_adjustments.DspBidAdjustments.list_associations
   :noindex: