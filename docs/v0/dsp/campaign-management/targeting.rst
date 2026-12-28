Targeting
=========

.. list-table::
   :header-rows: 0
   :widths: 30 70

   * - Vendor docs
     - `https://advertising.amazon.com/API/docs/en-us/dsp-universal-targeting#tag/Targets <https://advertising.amazon.com/API/docs/en-us/dsp-universal-targeting#tag/Targets>`_
   * - Specification
     - `https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/AmazonAdsDSPAPITargets-V1_prod_3p.json <https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/AmazonAdsDSPAPITargets-V1_prod_3p.json>`_
   * - **Class**
     - ``ad_api.api.dsp.targeting.DspTargeting``

.. autoclass:: ad_api.api.dsp.targeting.DspTargeting
   :noindex:
   :no-members:

.. _dsp-targeting-create:

create_targets
--------------

POST /dsp/v1/targets -- CreateDspTargetsV1

.. automethod:: ad_api.api.dsp.targeting.DspTargeting.create_targets
   :noindex:

.. _dsp-targeting-delete:

delete_targets
--------------

POST /dsp/v1/targets/delete -- DeleteTargetsByIdV1

.. automethod:: ad_api.api.dsp.targeting.DspTargeting.delete_targets
   :noindex:

.. _dsp-targeting-delete-object:

delete_targets_by_object
------------------------

POST /dsp/v1/targets/deleteByObject -- DeleteDspTargetsV1

.. automethod:: ad_api.api.dsp.targeting.DspTargeting.delete_targets_by_object
   :noindex:

.. _dsp-targeting-list:

list_targets
------------

POST /dsp/v1/targets/list -- ListDspTargetsV1

.. automethod:: ad_api.api.dsp.targeting.DspTargeting.list_targets
   :noindex: