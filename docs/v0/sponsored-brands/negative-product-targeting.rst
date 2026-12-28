Negative Product Targeting
==========================

.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/sponsored-brands/3-0/openapi#tag/Negative-product-targeting
    * - **Specification**
      - https://d3a0d0y2hgofx6.cloudfront.net/openapi/en-us/sponsored-brands/3-0/openapi.yaml
    * - **Class**
      - ``ad_api.api.sb.NegativeTargets``

.. autoclass:: ad_api.api.sb.NegativeTargets
   :noindex:
   :no-members:

.. _v3-list-negative-targets:

list_negative_targets
---------------------

POST /sb/negativeTargets/list -- listNegativeTargets

.. automethod:: ad_api.api.sb.NegativeTargets.list_negative_targets
   :noindex:

.. _v3-create-negative-targets:

create_negative_targets
-----------------------

POST /sb/negativeTargets -- createNegativeTargets

.. automethod:: ad_api.api.sb.NegativeTargets.create_negative_targets
   :noindex:

.. _v3-update-negative-targets:

update_negative_targets
-----------------------

PUT /sb/negativeTargets -- updateNegativeTargets

.. automethod:: ad_api.api.sb.NegativeTargets.edit_negative_targets
   :noindex:

.. _v3-get-negative-target:

get_negative_target
-------------------

GET /sb/negativeTargets/{negativeTargetId} -- getNegativeTarget

.. automethod:: ad_api.api.sb.NegativeTargets.get_negative_target
   :noindex:

.. _v3-archive-negative-target:

archive_negative_target
-----------------------

DELETE /sb/negativeTargets/{negativeTargetId} -- archiveNegativeTarget

.. automethod:: ad_api.api.sb.NegativeTargets.delete_negative_target
   :noindex:
