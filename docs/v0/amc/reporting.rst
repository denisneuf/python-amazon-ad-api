AMC Reporting
=============

.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/amc-reporting
    * - **Specification**
      - `https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/WorkflowManagementService_prod_3p.json <https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/WorkflowManagementService_prod_3p.json>`_
    * - **Class**
      - ``ad_api.api.amc.reporting.Reporting``

AMC Reporting operations.

.. autoclass:: ad_api.api.amc.reporting.Reporting
   :noindex:
   :no-members:

.. _amc-reporting-data-sources:

Data sources
------------

.. _amc-reporting-list-data-sources:

list_data_sources
~~~~~~~~~~~~~~~~~

GET /amc/reporting/{instanceId}/dataSources -- listDataSources

Returns a list of available data sources.

.. automethod:: ad_api.api.amc.reporting.Reporting.list_data_sources
   :noindex:

.. _amc-reporting-get-data-source:

get_data_source
~~~~~~~~~~~~~~~

GET /amc/reporting/{instanceId}/dataSources/{dataSourceId} -- getDataSource

Gets information about the requested data source.

.. automethod:: ad_api.api.amc.reporting.Reporting.get_data_source
   :noindex:

.. _amc-reporting-schedules:

Schedules
---------

.. _amc-reporting-list-schedules:

list_schedules
~~~~~~~~~~~~~~

GET /amc/reporting/{instanceId}/schedules -- listSchedules

Returns a list of schedules.

.. automethod:: ad_api.api.amc.reporting.Reporting.list_schedules
   :noindex:

.. _amc-reporting-create-schedule:

create_schedule
~~~~~~~~~~~~~~~

POST /amc/reporting/{instanceId}/schedules -- createSchedule

Creates a new schedule.

.. automethod:: ad_api.api.amc.reporting.Reporting.create_schedule
   :noindex:

.. _amc-reporting-delete-schedule:

delete_schedule
~~~~~~~~~~~~~~~

DELETE /amc/reporting/{instanceId}/schedules/{scheduleId} -- deleteSchedule

Deletes the requested schedule.

.. automethod:: ad_api.api.amc.reporting.Reporting.delete_schedule
   :noindex:

.. _amc-reporting-get-schedule:

get_schedule
~~~~~~~~~~~~

GET /amc/reporting/{instanceId}/schedules/{scheduleId} -- getSchedule

Gets the requested schedule.

.. automethod:: ad_api.api.amc.reporting.Reporting.get_schedule
   :noindex:

.. _amc-reporting-update-schedule:

update_schedule
~~~~~~~~~~~~~~~

PUT /amc/reporting/{instanceId}/schedules/{scheduleId} -- updateSchedule

Updates the requested schedule.

.. automethod:: ad_api.api.amc.reporting.Reporting.update_schedule
   :noindex:

.. _amc-reporting-workflow-executions:

Workflow executions
-------------------

.. _amc-reporting-list-workflow-executions:

list_workflow_executions
~~~~~~~~~~~~~~~~~~~~~~~~

GET /amc/reporting/{instanceId}/workflowExecutions -- listWorkflowExecutions

Returns a list of workflow executions.

.. automethod:: ad_api.api.amc.reporting.Reporting.list_workflow_executions
   :noindex:

.. _amc-reporting-create-workflow-execution:

create_workflow_execution
~~~~~~~~~~~~~~~~~~~~~~~~~

POST /amc/reporting/{instanceId}/workflowExecutions -- createWorkflowExecution

Creates a new workflow execution.

.. automethod:: ad_api.api.amc.reporting.Reporting.create_workflow_execution
   :noindex:

.. _amc-reporting-get-workflow-execution:

get_workflow_execution
~~~~~~~~~~~~~~~~~~~~~~

GET /amc/reporting/{instanceId}/workflowExecutions/{workflowExecutionId} -- getWorkflowExecution

Gets status information about the requested workflow execution.

.. automethod:: ad_api.api.amc.reporting.Reporting.get_workflow_execution
   :noindex:

.. _amc-reporting-update-workflow-execution:

update_workflow_execution
~~~~~~~~~~~~~~~~~~~~~~~~~

PUT /amc/reporting/{instanceId}/workflowExecutions/{workflowExecutionId} -- UpdateWorkflowExecution

Updates the requested workflow execution.

.. automethod:: ad_api.api.amc.reporting.Reporting.update_workflow_execution
   :noindex:

.. _amc-reporting-get-workflow-execution-download-urls:

get_workflow_execution_download_urls
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

GET /amc/reporting/{instanceId}/workflowExecutions/{workflowExecutionId}/downloadUrls -- getWorkflowExecutionDownloadUrls

Retrieves pre-signed url for downloading workflow execution results from S3.

.. automethod:: ad_api.api.amc.reporting.Reporting.get_workflow_execution_download_urls
   :noindex:

.. _amc-reporting-workflows:

Workflows
---------

.. _amc-reporting-list-workflows:

list_workflows
~~~~~~~~~~~~~~

GET /amc/reporting/{instanceId}/workflows -- listWorkflows

Returns a list of workflows.

.. automethod:: ad_api.api.amc.reporting.Reporting.list_workflows
   :noindex:

.. _amc-reporting-create-workflow:

create_workflow
~~~~~~~~~~~~~~~

POST /amc/reporting/{instanceId}/workflows -- createWorkflow

Creates a new workflow.

.. automethod:: ad_api.api.amc.reporting.Reporting.create_workflow
   :noindex:

.. _amc-reporting-delete-workflow:

delete_workflow
~~~~~~~~~~~~~~~

DELETE /amc/reporting/{instanceId}/workflows/{workflowId} -- deleteWorkflow

Deletes the requested workflow.

.. automethod:: ad_api.api.amc.reporting.Reporting.delete_workflow
   :noindex:

.. _amc-reporting-get-workflow:

get_workflow
~~~~~~~~~~~~

GET /amc/reporting/{instanceId}/workflows/{workflowId} -- getWorkflow

Gets the requested workflow.

.. automethod:: ad_api.api.amc.reporting.Reporting.get_workflow
   :noindex:

.. _amc-reporting-update-workflow:

update_workflow
~~~~~~~~~~~~~~~

PUT /amc/reporting/{instanceId}/workflows/{workflowId} -- updateWorkflow

Updates the requested workflow.

.. automethod:: ad_api.api.amc.reporting.Reporting.update_workflow
   :noindex: