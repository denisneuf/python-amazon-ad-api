Data Sources
============

.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/amazon-marketing-cloud/reporting#tag/Data-Sources
    * - **Specification**
      - https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/WorkflowManagementService_prod_3p.json

Endpoints for listing and retrieving available data sources for AMC workflow queries.

.. autoclass:: ad_api.api.amc.Reporting
   :members: list_data_sources, get_data_source
   :member-order: bysource
   :noindex:

.. toctree::
    :maxdepth: 1
    :titlesonly:
    :hidden:

    data_sources/list_data_sources
    data_sources/get_data_source