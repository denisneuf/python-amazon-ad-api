Inventory groups
================

.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/dsp-inventory-groups
    * - **Specification**
      - `https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/InventoryGroups_prod_3p.json <https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/InventoryGroups_prod_3p.json>`_
    * - **Class**
      - ``ad_api.api.dsp.inventory_groups.DspInventoryGroups``

Inventory groups operations.

.. autoclass:: ad_api.api.dsp.inventory_groups.DspInventoryGroups
   :noindex:
   :no-members:

.. _dsp-inv-groups-supply-package:

Supply Package
--------------

.. _dsp-inv-groups-create-package:

create_package
~~~~~~~~~~~~~~

POST /dsp/inventory/packages -- CreateSupplyPackage

Creates a new supply package.

.. automethod:: ad_api.api.dsp.inventory_groups.DspInventoryGroups.create_package
   :noindex:

.. _dsp-inv-groups-list-packages:

list_packages
~~~~~~~~~~~~~

POST /dsp/inventory/packages/list -- ListSupplyPackages

Gets a list of supply packages.

.. automethod:: ad_api.api.dsp.inventory_groups.DspInventoryGroups.list_packages
   :noindex:

.. _dsp-inv-groups-update-package:

update_package
~~~~~~~~~~~~~~

PUT /dsp/inventory/packages/{supplyPackageId} -- UpdateSupplyPackage

Edits a supply package.

.. automethod:: ad_api.api.dsp.inventory_groups.DspInventoryGroups.update_package
   :noindex:

.. _dsp-inv-groups-discovery:

Discovery
---------

.. _dsp-inv-groups-list-inventory-source-groups:

list_inventory_source_groups
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

POST /dsp/inventorySourceInventoryGroups/list -- ListCMInventoryDiscoveryInventoryGroups

Get eligible inventory groups.

.. automethod:: ad_api.api.dsp.inventory_groups.DspInventoryGroups.list_inventory_source_groups
   :noindex:

.. _dsp-inv-groups-inventory-group:

Inventory Group
---------------

.. _dsp-inv-groups-list-eligible-inventory-groups:

list_eligible_inventory_groups
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

POST /dsp/v1/inventory/eligibility/inventoryGroups/list -- DspApiListEligibleInventoryGroupsV1

Gets the eligible inventory groups for the specified inventory type.

.. automethod:: ad_api.api.dsp.inventory_groups.DspInventoryGroups.list_eligible_inventory_groups
   :noindex:

.. _dsp-inv-groups-create-inventory-group:

create_inventory_group
~~~~~~~~~~~~~~~~~~~~~~

POST /dsp/v1/inventory/inventoryGroups -- DspApiCreateInventoryGroupV1

Creates a new inventory group with the configuration provided in the request body.

.. automethod:: ad_api.api.dsp.inventory_groups.DspInventoryGroups.create_inventory_group
   :noindex:

.. _dsp-inv-groups-update-inventory-group:

update_inventory_group
~~~~~~~~~~~~~~~~~~~~~~

PUT /dsp/v1/inventory/inventoryGroups -- DspApiUpdateInventoryGroupV1

Updates an inventory group by overwriting the existing metadata.

.. automethod:: ad_api.api.dsp.inventory_groups.DspInventoryGroups.update_inventory_group
   :noindex:

.. _dsp-inv-groups-list-inventory-groups:

list_inventory_groups
~~~~~~~~~~~~~~~~~~~~~

POST /dsp/v1/inventory/inventoryGroups/list -- DspApiListInventoryGroupsV1

Gets a list of inventory groups based on sorting and filtering criteria.

.. automethod:: ad_api.api.dsp.inventory_groups.DspInventoryGroups.list_inventory_groups
   :noindex:

.. _dsp-inv-groups-list-inventory-group-ad-groups:

list_inventory_group_ad_groups
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

POST /dsp/v1/inventory/inventoryGroups/{inventoryGroupId}/adgroups/list -- ListAdGroupsForInventoryGroup

Lists ad groups that the inventory group is applied to.

.. automethod:: ad_api.api.dsp.inventory_groups.DspInventoryGroups.list_inventory_group_ad_groups
   :noindex:
