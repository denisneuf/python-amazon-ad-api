Inventory groups
================

.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/inventory-groups
    * - **Specification**
      - https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/InventoryGroups_prod_3p.json

Supply packages and inventory groups: the bundles of supply a deal can buy.

.. toctree::
    :maxdepth: 1
    :titlesonly:

    inventory_groups/create_package
    inventory_groups/list_packages
    inventory_groups/update_package
    inventory_groups/list_inventory_source_groups
    inventory_groups/list_eligible_inventory_groups
    inventory_groups/create_inventory_group
    inventory_groups/update_inventory_group
    inventory_groups/list_inventory_groups
    inventory_groups/list_inventory_group_ad_groups

.. autoclass:: ad_api.api.dsp.DspInventoryGroups
    :noindex:

    ### Endpoint map

    .. list-table::
        :header-rows: 1

       * - Path
         - Method
         - Answer
       * - ``POST /dsp/inventory/packages``
         - ``create_package``
         - ``201``
       * - ``POST /dsp/inventory/packages/list``
         - ``list_packages``
         - ``200``
       * - ``PUT /dsp/inventory/packages/{supplyPackageId}``
         - ``update_package``
         - ``204 (no body)``
       * - ``POST /dsp/inventorySourceInventoryGroups/list``
         - ``list_inventory_source_groups``
         - ``200``
       * - ``POST /dsp/v1/inventory/eligibility/inventoryGroups/list``
         - ``list_eligible_inventory_groups``
         - ``200``
       * - ``POST /dsp/v1/inventory/inventoryGroups``
         - ``create_inventory_group``
         - ``201``
       * - ``PUT /dsp/v1/inventory/inventoryGroups``
         - ``update_inventory_group``
         - ``204 (no body)``
       * - ``POST /dsp/v1/inventory/inventoryGroups/list``
         - ``list_inventory_groups``
         - ``200``
       * - ``POST /dsp/v1/inventory/inventoryGroups/{inventoryGroupId}/adgroups/list``
         - ``list_inventory_group_ad_groups``
         - ``200``

    ### Notes

    **Two generations side by side:** ``/dsp/inventory/packages`` speaks ``vnd.supplypackages``; ``/dsp/v1/inventory/inventoryGroups`` speaks plain ``application/json`` and carries the ``v1`` in the path.

    ``list_inventory_source_groups`` asks as ``inventorydiscoveryinventorygroups`` and **answers as ``supplypackages``**.

    ``201`` on the creates, ``204`` **with no body** on the two updates.

    ### Example

    .. code-block:: python

        from ad_api.api import DspInventoryGroups

        client = DspInventoryGroups(account='my_account', debug=False)

        res = client.create_package(...)
