Instance Management
===================

.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/amc-administration#tag/Instance-management
    * - **Specification**
      - https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/AMCAdministration_prod_3p.json

Endpoints for managing AMC instances and their advertisers.

.. autoclass:: ad_api.api.amc.Administration
   :members: list_instances, create_instance, delete_instance, get_instance, update_instance, get_instance_advertisers, list_advertiser_updates, create_advertiser_update, get_advertiser_update, update_instance_customer_aws_account
   :member-order: bysource
   :noindex:

.. toctree::
    :maxdepth: 1
    :titlesonly:
    :hidden:

    instance_management/list_instances
    instance_management/create_instance
    instance_management/delete_instance
    instance_management/get_instance
    instance_management/update_instance
    instance_management/get_instance_advertisers
    instance_management/list_advertiser_updates
    instance_management/create_advertiser_update
    instance_management/get_advertiser_update
    instance_management/update_instance_customer_aws_account