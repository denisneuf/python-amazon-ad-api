Workflow Executions
===================

.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/amazon-marketing-cloud/reporting#tag/Workflow-Executions
    * - **Specification**
      - https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/WorkflowManagementService_prod_3p.json

Endpoints for managing workflow executions: list, create, get, update, cancel, and download results.

.. autoclass:: ad_api.api.amc.Reporting
   :members: list_workflow_executions, create_workflow_execution, get_workflow_execution, update_workflow_execution, get_workflow_execution_download_urls
   :member-order: bysource
   :noindex:

.. toctree::
    :maxdepth: 1
    :titlesonly:
    :hidden:

    workflow_executions/list_workflow_executions
    workflow_executions/create_workflow_execution
    workflow_executions/get_workflow_execution
    workflow_executions/update_workflow_execution
    workflow_executions/get_workflow_execution_download_urls