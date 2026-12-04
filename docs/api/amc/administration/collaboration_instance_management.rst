Collaboration Instance Management
=================================

.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/amc-administration#tag/Collaboration-instance-management
    * - **Specification**
      - https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/AMCAdministration_prod_3p.json

Endpoints for managing AWS Clean Rooms collaborations within an AMC instance.

.. autoclass:: ad_api.api.amc.Administration
   :members: get_instance_collaboration, create_collaboration_id_mapping_table, list_collaboration_id_mapping_tables, delete_collaboration_id_mapping_table, get_collaboration_id_mapping_job_for_tracking_id, list_collaboration_id_mapping_jobs, get_collaboration_id_mapping_job, refresh_collaboration_id_mapping_table, list_collaboration_id_namespaces, create_collaboration, update_collaboration_customer, add_collaboration_customer_partners, update_collaboration_customer_partners, delete_collaboration_customer_partner
   :member-order: bysource
   :noindex:

.. toctree::
    :maxdepth: 1
    :titlesonly:
    :hidden:

    collaboration_instance_management/get_instance_collaboration
    collaboration_instance_management/create_collaboration_id_mapping_table
    collaboration_instance_management/list_collaboration_id_mapping_tables
    collaboration_instance_management/delete_collaboration_id_mapping_table
    collaboration_instance_management/get_collaboration_id_mapping_job_for_tracking_id
    collaboration_instance_management/list_collaboration_id_mapping_jobs
    collaboration_instance_management/get_collaboration_id_mapping_job
    collaboration_instance_management/refresh_collaboration_id_mapping_table
    collaboration_instance_management/list_collaboration_id_namespaces
    collaboration_instance_management/create_collaboration
    collaboration_instance_management/update_collaboration_customer
    collaboration_instance_management/add_collaboration_customer_partners
    collaboration_instance_management/update_collaboration_customer_partners
    collaboration_instance_management/delete_collaboration_customer_partner