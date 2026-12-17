AMC Reporting
=============

.. list-table::
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/amazon-marketing-cloud/reporting
    * - **Specification**
      - https://d1y2lf8k3vrkfu.cloudfront.net/openapi/en-us/dest/WorkflowManagementService_prod_3p.json

The AMC Reporting API (Workflow Management Service) manages workflows, schedules, workflow executions, and data sources for AMC instances.

The vendor organizes this family into four sections:

.. list-table::
    :header-rows: 1
    :widths: 30 70

    * - Section
      - Description
    * - `Data Sources <reporting/data_sources.html>`_
      - List and retrieve available data sources for workflow queries
    * - `Schedules <reporting/schedules.html>`_
      - Create, list, get, update, and delete workflow schedules
    * - `Workflow Executions <reporting/workflow_executions.html>`_
      - List, create, get, update workflow executions and download results
    * - `Workflows <reporting/workflows.html>`_
      - Create, list, get, update, and delete workflows

.. toctree::
    :maxdepth: 1
    :titlesonly:
    :hidden:

    reporting/data_sources
    reporting/schedules
    reporting/workflow_executions
    reporting/workflows

.. autoclass:: ad_api.api.amc.Reporting
   :members: list_data_sources, get_data_source, list_schedules, create_schedule, get_schedule, update_schedule, delete_schedule, list_workflow_executions, create_workflow_execution, get_workflow_execution, update_workflow_execution, get_workflow_execution_download_urls, list_workflows, create_workflow, get_workflow, update_workflow, delete_workflow
   :member-order: bysource
   :noindex:

    ### Example listing data sources

    .. code-block:: python

        import logging
        from ad_api.api.amc import Reporting

        logging.basicConfig(
            level=logging.INFO,
            format="%(asctime)s:%(levelname)s:%(message)s"
        )

        def list_data_sources():

            try:

                result = Reporting(debug=True).list_data_sources(
                    instance_id="your-amc-instance-id",
                    amazon_advertising_api_advertiser_id="your-advertiser-id",
                    amazon_advertising_api_marketplace_id="your-marketplace-id"
                )

                logging.info(result)

            except Exception as error:
                logging.info(error)

        if __name__ == '__main__':

            list_data_sources()