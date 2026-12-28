Product Targeting
=================

.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/sponsored-brands/3-0/openapi#tag/Product-targeting
    * - **Specification**
      - https://d3a0d0y2hgofx6.cloudfront.net/openapi/en-us/sponsored-brands/3-0/openapi.yaml
    * - **Class**
      - ``ad_api.api.sb.Targets``

.. autoclass:: ad_api.api.sb.Targets
   :noindex:
   :no-members:

.. _v3-list-targets:

list_targets
------------

POST /sb/targets/list -- listTargets

.. automethod:: ad_api.api.sb.Targets.list_products_targets
   :noindex:

.. _v3-create-targets:

create_targets
--------------

POST /sb/targets -- createTargets

.. automethod:: ad_api.api.sb.Targets.create_products_targets
   :noindex:

.. _v3-update-targets:

update_targets
--------------

PUT /sb/targets -- updateTargets

.. automethod:: ad_api.api.sb.Targets.edit_products_targets
   :noindex:

.. _v3-get-target:

get_target
----------

GET /sb/targets/{targetId} -- getTarget

.. automethod:: ad_api.api.sb.Targets.get_products_target
   :noindex:

.. _v3-archive-target:

archive_target
--------------

DELETE /sb/targets/{targetId} -- archiveTarget

.. automethod:: ad_api.api.sb.Targets.delete_products_target
   :noindex:
