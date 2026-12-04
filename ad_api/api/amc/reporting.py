from ad_api.base import Client, sp_endpoint, fill_query_params, ApiResponse, Utils


class Reporting(Client):
    r"""
    Reporting(account='default', marketplace: Marketplaces = Marketplaces.EU, credentials=None, debug=False)

    Amazon Marketing Cloud - Reporting (Workflow Management Service)

    Endpoints under ``/amc/reporting/{instanceId}/...`` for managing AMC workflows,
    schedules, workflow executions, and data sources.

    All endpoints require the ``Amazon-Advertising-API-ClientId`` header
    (sent automatically from ``client_id`` in credentials) and the
    ``Amazon-Advertising-API-AdvertiserId`` and ``Amazon-Advertising-API-MarketplaceId`` headers.

    The ``Amazon-Advertising-API-Scope`` header is optional (from ``profile_id``).
    The ``Amazon-Ads-AccountId`` header is optional (from ``account_id``) for some endpoints.

    Request/response media types vary by resource:
    - Data sources: ``application/vnd.amcdatasources.v{version}+json``
    - Schedules: ``application/vnd.amcschedules.v{version}+json``
    - Workflow executions: ``application/vnd.amcworkflowexecutions.v{version}+json``
    - Workflows: ``application/vnd.amcworkflows.v{version}+json``
    """

    # Data Sources

    @sp_endpoint('/amc/reporting/{}/dataSources', method='GET', headers=[])
    def list_data_sources(self, instance_id: str, version: str = "1", next_token: str = None,
                           amazon_advertising_api_advertiser_id: str = None,
                           amazon_advertising_api_marketplace_id: str = None,
                           **kwargs) -> ApiResponse:
        r"""
        list_data_sources(instance_id: str, version: str = "1", next_token: str = None,
                           amazon_advertising_api_advertiser_id: str = None,
                           amazon_advertising_api_marketplace_id: str = None) -> ApiResponse

        Returns a list of available data sources (operationId: listDataSources)

        Path Parameters
            | **instanceId** (string) [required] The AMC instance ID

        Query Parameters
            | **nextToken** (string) [optional] Token to retrieve subsequent page of results

        Headers
            | **Amazon-Advertising-API-ClientId** (string) [required] Sent from credentials
            | **Amazon-Advertising-API-AdvertiserId** (string) [required] The AMC Account ID
            | **Amazon-Advertising-API-MarketplaceId** (string) [required] The Marketplace ID

        Returns
            ApiResponse
                | **dataSources** (array)
                    | **dataSourceId** (string)
                    | **name** (string)
                    | **description** (string)
                    | **tableName** (string)
                    | **category** (string)
                    | **version** (string)
                    | **createdAt** (string)
                    | **updatedAt** (string)
                | **nextToken** (string)

        """
        media_type = f'application/vnd.amcdatasources.v{version}+json'
        headers = {"Accept": media_type, "Content-Type": media_type}
        if amazon_advertising_api_advertiser_id:
            headers['Amazon-Advertising-API-AdvertiserId'] = amazon_advertising_api_advertiser_id
        if amazon_advertising_api_marketplace_id:
            headers['Amazon-Advertising-API-MarketplaceId'] = amazon_advertising_api_marketplace_id
        path = fill_query_params(kwargs.pop('path'), instance_id)
        params = dict(kwargs)
        if next_token:
            params['nextToken'] = next_token
        return self._request(path, params=params, headers=headers)

    @sp_endpoint('/amc/reporting/{}/dataSources/{}', method='GET', headers=[])
    def get_data_source(self, instance_id: str, data_source_id: str, version: str = "1",
                         amazon_advertising_api_advertiser_id: str = None,
                         amazon_advertising_api_marketplace_id: str = None,
                         **kwargs) -> ApiResponse:
        r"""
        get_data_source(instance_id: str, data_source_id: str, version: str = "1",
                         amazon_advertising_api_advertiser_id: str = None,
                         amazon_advertising_api_marketplace_id: str = None) -> ApiResponse

        Gets information about the requested data source (operationId: getDataSource)

        Path Parameters
            | **instanceId** (string) [required] The AMC instance ID
            | **dataSourceId** (string) [required] The data source ID

        Headers
            | **Amazon-Advertising-API-ClientId** (string) [required] Sent from credentials
            | **Amazon-Advertising-API-AdvertiserId** (string) [required] The AMC Account ID
            | **Amazon-Advertising-API-MarketplaceId** (string) [required] The Marketplace ID

        Returns
            ApiResponse
                | **dataSourceId** (string)
                | **name** (string)
                | **description** (string)
                | **tableName** (string)
                | **category** (string)
                | **version** (string)
                | **createdAt** (string)
                | **updatedAt** (string)

        """
        media_type = f'application/vnd.amcdatasources.v{version}+json'
        headers = {"Accept": media_type, "Content-Type": media_type}
        if amazon_advertising_api_advertiser_id:
            headers['Amazon-Advertising-API-AdvertiserId'] = amazon_advertising_api_advertiser_id
        if amazon_advertising_api_marketplace_id:
            headers['Amazon-Advertising-API-MarketplaceId'] = amazon_advertising_api_marketplace_id
        path = fill_query_params(kwargs.pop('path'), instance_id, data_source_id)
        params = dict(kwargs)
        return self._request(path, params=params, headers=headers)

    # Schedules

    @sp_endpoint('/amc/reporting/{}/schedules', method='GET', headers=[])
    def list_schedules(self, instance_id: str, version: str = "1", next_token: str = None,
                        amazon_advertising_api_advertiser_id: str = None,
                        amazon_advertising_api_marketplace_id: str = None,
                        selector: str = "account_id",
                        **kwargs) -> ApiResponse:
        r"""
        list_schedules(instance_id: str, version: str = "1", next_token: str = None,
                        amazon_advertising_api_advertiser_id: str = None,
                        amazon_advertising_api_marketplace_id: str = None,
                        selector: str = "account_id") -> ApiResponse

        Returns a list of schedules (operationId: listSchedules)

        Path Parameters
            | **instanceId** (string) [required] The AMC instance ID

        Query Parameters
            | **nextToken** (string) [optional] Token to retrieve subsequent page of results

        Headers
            | **Amazon-Advertising-API-ClientId** (string) [required] Sent from credentials
            | **Amazon-Advertising-API-AdvertiserId** (string) [required] The AMC Account ID
            | **Amazon-Advertising-API-MarketplaceId** (string) [required] The Marketplace ID
            | **Amazon-Ads-AccountId** (string) [optional] From account_id (via selector)

        Returns
            ApiResponse
                | **schedules** (array)
                    | **scheduleId** (string)
                    | **name** (string)
                    | **description** (string)
                    | **workflowId** (string)
                    | **cronExpression** (string)
                    | **timezone** (string)
                    | **status** (string)
                    | **createdAt** (string)
                    | **updatedAt** (string)
                | **nextToken** (string)

        """
        media_type = f'application/vnd.amcschedules.v{version}+json'
        headers = {"Accept": media_type, "Content-Type": media_type}
        if amazon_advertising_api_advertiser_id:
            headers['Amazon-Advertising-API-AdvertiserId'] = amazon_advertising_api_advertiser_id
        if amazon_advertising_api_marketplace_id:
            headers['Amazon-Advertising-API-MarketplaceId'] = amazon_advertising_api_marketplace_id
        path = fill_query_params(kwargs.pop('path'), instance_id)
        params = dict(kwargs)
        if next_token:
            params['nextToken'] = next_token
        return self._request(path, params=params, headers=headers, selector=selector)

    @sp_endpoint('/amc/reporting/{}/schedules', method='POST', headers=[])
    def create_schedule(self, instance_id: str, body: dict, version: str = "1",
                         amazon_advertising_api_advertiser_id: str = None,
                         amazon_advertising_api_marketplace_id: str = None,
                         selector: str = "account_id",
                         **kwargs) -> ApiResponse:
        r"""
        create_schedule(instance_id: str, body: dict, version: str = "1",
                         amazon_advertising_api_advertiser_id: str = None,
                         amazon_advertising_api_marketplace_id: str = None,
                         selector: str = "account_id") -> ApiResponse

        Creates a new schedule (operationId: createSchedule)

        Path Parameters
            | **instanceId** (string) [required] The AMC instance ID

        Request Body (application/vnd.amcschedules.v{version}+json)
            | **name** (string) [required]
            | **description** (string) [optional]
            | **workflowId** (string) [required]
            | **cronExpression** (string) [required]
            | **timezone** (string) [required]

        Headers
            | **Amazon-Advertising-API-ClientId** (string) [required] Sent from credentials
            | **Amazon-Advertising-API-AdvertiserId** (string) [required] The AMC Account ID
            | **Amazon-Advertising-API-MarketplaceId** (string) [required] The Marketplace ID
            | **Amazon-Ads-AccountId** (string) [optional] From account_id (via selector)

        Returns
            ApiResponse
                | **scheduleId** (string)
                | **name** (string)
                | **description** (string)
                | **workflowId** (string)
                | **cronExpression** (string)
                | **timezone** (string)
                | **status** (string)
                | **createdAt** (string)
                | **updatedAt** (string)

        """
        media_type = f'application/vnd.amcschedules.v{version}+json'
        headers = {"Accept": media_type, "Content-Type": media_type}
        if amazon_advertising_api_advertiser_id:
            headers['Amazon-Advertising-API-AdvertiserId'] = amazon_advertising_api_advertiser_id
        if amazon_advertising_api_marketplace_id:
            headers['Amazon-Advertising-API-MarketplaceId'] = amazon_advertising_api_marketplace_id
        path = fill_query_params(kwargs.pop('path'), instance_id)
        params = dict(kwargs)
        return self._request(
            path,
            data=Utils.convert_body(body, False),
            params=params,
            headers=headers,
            selector=selector
        )

    @sp_endpoint('/amc/reporting/{}/schedules/{}', method='DELETE', headers=[])
    def delete_schedule(self, instance_id: str, schedule_id: str, version: str = "1",
                         amazon_advertising_api_advertiser_id: str = None,
                         amazon_advertising_api_marketplace_id: str = None,
                         selector: str = "account_id",
                         **kwargs) -> ApiResponse:
        r"""
        delete_schedule(instance_id: str, schedule_id: str, version: str = "1",
                         amazon_advertising_api_advertiser_id: str = None,
                         amazon_advertising_api_marketplace_id: str = None,
                         selector: str = "account_id") -> ApiResponse

        Deletes the requested schedule (operationId: deleteSchedule)

        Path Parameters
            | **instanceId** (string) [required] The AMC instance ID
            | **scheduleId** (string) [required] The schedule ID

        Headers
            | **Amazon-Advertising-API-ClientId** (string) [required] Sent from credentials
            | **Amazon-Advertising-API-AdvertiserId** (string) [required] The AMC Account ID
            | **Amazon-Advertising-API-MarketplaceId** (string) [required] The Marketplace ID
            | **Amazon-Ads-AccountId** (string) [optional] From account_id (via selector)

        Returns
            ApiResponse (empty on success)

        """
        media_type = f'application/vnd.amcschedules.v{version}+json'
        headers = {"Accept": media_type, "Content-Type": media_type}
        if amazon_advertising_api_advertiser_id:
            headers['Amazon-Advertising-API-AdvertiserId'] = amazon_advertising_api_advertiser_id
        if amazon_advertising_api_marketplace_id:
            headers['Amazon-Advertising-API-MarketplaceId'] = amazon_advertising_api_marketplace_id
        path = fill_query_params(kwargs.pop('path'), instance_id, schedule_id)
        params = dict(kwargs)
        return self._request(path, params=params, headers=headers, selector=selector)

    @sp_endpoint('/amc/reporting/{}/schedules/{}', method='GET', headers=[])
    def get_schedule(self, instance_id: str, schedule_id: str, version: str = "1",
                      amazon_advertising_api_advertiser_id: str = None,
                      amazon_advertising_api_marketplace_id: str = None,
                      selector: str = "account_id",
                      **kwargs) -> ApiResponse:
        r"""
        get_schedule(instance_id: str, schedule_id: str, version: str = "1",
                      amazon_advertising_api_advertiser_id: str = None,
                      amazon_advertising_api_marketplace_id: str = None,
                      selector: str = "account_id") -> ApiResponse

        Gets the requested schedule (operationId: getSchedule)

        Path Parameters
            | **instanceId** (string) [required] The AMC instance ID
            | **scheduleId** (string) [required] The schedule ID

        Headers
            | **Amazon-Advertising-API-ClientId** (string) [required] Sent from credentials
            | **Amazon-Advertising-API-AdvertiserId** (string) [required] The AMC Account ID
            | **Amazon-Advertising-API-MarketplaceId** (string) [required] The Marketplace ID
            | **Amazon-Ads-AccountId** (string) [optional] From account_id (via selector)

        Returns
            ApiResponse
                | **scheduleId** (string)
                | **name** (string)
                | **description** (string)
                | **workflowId** (string)
                | **cronExpression** (string)
                | **timezone** (string)
                | **status** (string)
                | **createdAt** (string)
                | **updatedAt** (string)

        """
        media_type = f'application/vnd.amcschedules.v{version}+json'
        headers = {"Accept": media_type, "Content-Type": media_type}
        if amazon_advertising_api_advertiser_id:
            headers['Amazon-Advertising-API-AdvertiserId'] = amazon_advertising_api_advertiser_id
        if amazon_advertising_api_marketplace_id:
            headers['Amazon-Advertising-API-MarketplaceId'] = amazon_advertising_api_marketplace_id
        path = fill_query_params(kwargs.pop('path'), instance_id, schedule_id)
        params = dict(kwargs)
        return self._request(path, params=params, headers=headers, selector=selector)

    @sp_endpoint('/amc/reporting/{}/schedules/{}', method='PUT', headers=[])
    def update_schedule(self, instance_id: str, schedule_id: str, body: dict, version: str = "1",
                         amazon_advertising_api_advertiser_id: str = None,
                         amazon_advertising_api_marketplace_id: str = None,
                         selector: str = "account_id",
                         **kwargs) -> ApiResponse:
        r"""
        update_schedule(instance_id: str, schedule_id: str, body: dict, version: str = "1",
                         amazon_advertising_api_advertiser_id: str = None,
                         amazon_advertising_api_marketplace_id: str = None,
                         selector: str = "account_id") -> ApiResponse

        Updates the requested schedule (operationId: updateSchedule)

        Path Parameters
            | **instanceId** (string) [required] The AMC instance ID
            | **scheduleId** (string) [required] The schedule ID

        Request Body (application/vnd.amcschedules.v{version}+json)
            | **name** (string) [optional]
            | **description** (string) [optional]
            | **workflowId** (string) [optional]
            | **cronExpression** (string) [optional]
            | **timezone** (string) [optional]

        Headers
            | **Amazon-Advertising-API-ClientId** (string) [required] Sent from credentials
            | **Amazon-Advertising-API-AdvertiserId** (string) [required] The AMC Account ID
            | **Amazon-Advertising-API-MarketplaceId** (string) [required] The Marketplace ID
            | **Amazon-Ads-AccountId** (string) [optional] From account_id (via selector)

        Returns
            ApiResponse
                | **scheduleId** (string)
                | **name** (string)
                | **description** (string)
                | **workflowId** (string)
                | **cronExpression** (string)
                | **timezone** (string)
                | **status** (string)
                | **createdAt** (string)
                | **updatedAt** (string)

        """
        media_type = f'application/vnd.amcschedules.v{version}+json'
        headers = {"Accept": media_type, "Content-Type": media_type}
        if amazon_advertising_api_advertiser_id:
            headers['Amazon-Advertising-API-AdvertiserId'] = amazon_advertising_api_advertiser_id
        if amazon_advertising_api_marketplace_id:
            headers['Amazon-Advertising-API-MarketplaceId'] = amazon_advertising_api_marketplace_id
        path = fill_query_params(kwargs.pop('path'), instance_id, schedule_id)
        params = dict(kwargs)
        return self._request(
            path,
            data=Utils.convert_body(body, False),
            params=params,
            headers=headers,
            selector=selector
        )

    # Workflow Executions

    @sp_endpoint('/amc/reporting/{}/workflowExecutions', method='GET', headers=[])
    def list_workflow_executions(self, instance_id: str, version: str = "1", next_token: str = None,
                                  amazon_advertising_api_advertiser_id: str = None,
                                  amazon_advertising_api_marketplace_id: str = None,
                                  **kwargs) -> ApiResponse:
        r"""
        list_workflow_executions(instance_id: str, version: str = "1", next_token: str = None,
                                  amazon_advertising_api_advertiser_id: str = None,
                                  amazon_advertising_api_marketplace_id: str = None) -> ApiResponse

        Returns a list of workflow executions (operationId: listWorkflowExecutions)

        Path Parameters
            | **instanceId** (string) [required] The AMC instance ID

        Query Parameters
            | **nextToken** (string) [optional] Token to retrieve subsequent page of results

        Headers
            | **Amazon-Advertising-API-ClientId** (string) [required] Sent from credentials
            | **Amazon-Advertising-API-AdvertiserId** (string) [required] The AMC Account ID
            | **Amazon-Advertising-API-MarketplaceId** (string) [required] The Marketplace ID

        Returns
            ApiResponse
                | **workflowExecutions** (array)
                    | **workflowExecutionId** (string)
                    | **workflowId** (string)
                    | **status** (string)
                    | **startTime** (string)
                    | **endTime** (string)
                    | **createdAt** (string)
                    | **updatedAt** (string)
                | **nextToken** (string)

        """
        media_type = f'application/vnd.amcworkflowexecutions.v{version}+json'
        headers = {"Accept": media_type, "Content-Type": media_type}
        if amazon_advertising_api_advertiser_id:
            headers['Amazon-Advertising-API-AdvertiserId'] = amazon_advertising_api_advertiser_id
        if amazon_advertising_api_marketplace_id:
            headers['Amazon-Advertising-API-MarketplaceId'] = amazon_advertising_api_marketplace_id
        path = fill_query_params(kwargs.pop('path'), instance_id)
        params = dict(kwargs)
        if next_token:
            params['nextToken'] = next_token
        return self._request(path, params=params, headers=headers)

    @sp_endpoint('/amc/reporting/{}/workflowExecutions', method='POST', headers=[])
    def create_workflow_execution(self, instance_id: str, body: dict, version: str = "1",
                                   amazon_advertising_api_advertiser_id: str = None,
                                   amazon_advertising_api_marketplace_id: str = None,
                                   **kwargs) -> ApiResponse:
        r"""
        create_workflow_execution(instance_id: str, body: dict, version: str = "1",
                                   amazon_advertising_api_advertiser_id: str = None,
                                   amazon_advertising_api_marketplace_id: str = None) -> ApiResponse

        Creates a new workflow execution (operationId: createWorkflowExecution)

        Path Parameters
            | **instanceId** (string) [required] The AMC instance ID

        Request Body (application/vnd.amcworkflowexecutions.v{version}+json)
            | **workflowId** (string) [required]
            | **parameters** (object) [optional]

        Headers
            | **Amazon-Advertising-API-ClientId** (string) [required] Sent from credentials
            | **Amazon-Advertising-API-AdvertiserId** (string) [required] The AMC Account ID
            | **Amazon-Advertising-API-MarketplaceId** (string) [required] The Marketplace ID

        Returns
            ApiResponse
                | **workflowExecutionId** (string)
                | **workflowId** (string)
                | **status** (string)
                | **startTime** (string)
                | **endTime** (string)
                | **createdAt** (string)
                | **updatedAt** (string)

        """
        media_type = f'application/vnd.amcworkflowexecutions.v{version}+json'
        headers = {"Accept": media_type, "Content-Type": media_type}
        if amazon_advertising_api_advertiser_id:
            headers['Amazon-Advertising-API-AdvertiserId'] = amazon_advertising_api_advertiser_id
        if amazon_advertising_api_marketplace_id:
            headers['Amazon-Advertising-API-MarketplaceId'] = amazon_advertising_api_marketplace_id
        path = fill_query_params(kwargs.pop('path'), instance_id)
        params = dict(kwargs)
        return self._request(
            path,
            data=Utils.convert_body(body, False),
            params=params,
            headers=headers
        )

    @sp_endpoint('/amc/reporting/{}/workflowExecutions/{}', method='GET', headers=[])
    def get_workflow_execution(self, instance_id: str, workflow_execution_id: str, version: str = "1",
                                amazon_advertising_api_advertiser_id: str = None,
                                amazon_advertising_api_marketplace_id: str = None,
                                **kwargs) -> ApiResponse:
        r"""
        get_workflow_execution(instance_id: str, workflow_execution_id: str, version: str = "1",
                                amazon_advertising_api_advertiser_id: str = None,
                                amazon_advertising_api_marketplace_id: str = None) -> ApiResponse

        Gets status information about the requested workflow execution (operationId: getWorkflowExecution)

        Path Parameters
            | **instanceId** (string) [required] The AMC instance ID
            | **workflowExecutionId** (string) [required] The workflow execution ID

        Headers
            | **Amazon-Advertising-API-ClientId** (string) [required] Sent from credentials
            | **Amazon-Advertising-API-AdvertiserId** (string) [required] The AMC Account ID
            | **Amazon-Advertising-API-MarketplaceId** (string) [required] The Marketplace ID

        Returns
            ApiResponse
                | **workflowExecutionId** (string)
                | **workflowId** (string)
                | **status** (string)
                | **startTime** (string)
                | **endTime** (string)
                | **createdAt** (string)
                | **updatedAt** (string)

        """
        media_type = f'application/vnd.amcworkflowexecutions.v{version}+json'
        headers = {"Accept": media_type, "Content-Type": media_type}
        if amazon_advertising_api_advertiser_id:
            headers['Amazon-Advertising-API-AdvertiserId'] = amazon_advertising_api_advertiser_id
        if amazon_advertising_api_marketplace_id:
            headers['Amazon-Advertising-API-MarketplaceId'] = amazon_advertising_api_marketplace_id
        path = fill_query_params(kwargs.pop('path'), instance_id, workflow_execution_id)
        params = dict(kwargs)
        return self._request(path, params=params, headers=headers)

    @sp_endpoint('/amc/reporting/{}/workflowExecutions/{}', method='PUT', headers=[])
    def update_workflow_execution(self, instance_id: str, workflow_execution_id: str, body: dict, version: str = "1",
                                   amazon_advertising_api_advertiser_id: str = None,
                                   amazon_advertising_api_marketplace_id: str = None,
                                   **kwargs) -> ApiResponse:
        r"""
        update_workflow_execution(instance_id: str, workflow_execution_id: str, body: dict, version: str = "1",
                                   amazon_advertising_api_advertiser_id: str = None,
                                   amazon_advertising_api_marketplace_id: str = None) -> ApiResponse

        Updates the requested workflow execution (operationId: UpdateWorkflowExecution)

        Path Parameters
            | **instanceId** (string) [required] The AMC instance ID
            | **workflowExecutionId** (string) [required] The workflow execution ID

        Request Body (application/vnd.amcworkflowexecutions.v{version}+json)
            | **status** (string) [optional] e.g., CANCELLED

        Headers
            | **Amazon-Advertising-API-ClientId** (string) [required] Sent from credentials
            | **Amazon-Advertising-API-AdvertiserId** (string) [required] The AMC Account ID
            | **Amazon-Advertising-API-MarketplaceId** (string) [required] The Marketplace ID

        Returns
            ApiResponse
                | **workflowExecutionId** (string)
                | **workflowId** (string)
                | **status** (string)
                | **startTime** (string)
                | **endTime** (string)
                | **createdAt** (string)
                | **updatedAt** (string)

        """
        media_type = f'application/vnd.amcworkflowexecutions.v{version}+json'
        headers = {"Accept": media_type, "Content-Type": media_type}
        if amazon_advertising_api_advertiser_id:
            headers['Amazon-Advertising-API-AdvertiserId'] = amazon_advertising_api_advertiser_id
        if amazon_advertising_api_marketplace_id:
            headers['Amazon-Advertising-API-MarketplaceId'] = amazon_advertising_api_marketplace_id
        path = fill_query_params(kwargs.pop('path'), instance_id, workflow_execution_id)
        params = dict(kwargs)
        return self._request(
            path,
            data=Utils.convert_body(body, False),
            params=params,
            headers=headers
        )

    @sp_endpoint('/amc/reporting/{}/workflowExecutions/{}/downloadUrls', method='GET', headers=[])
    def get_workflow_execution_download_urls(self, instance_id: str, workflow_execution_id: str, version: str = "1",
                                              amazon_advertising_api_advertiser_id: str = None,
                                              amazon_advertising_api_marketplace_id: str = None,
                                              **kwargs) -> ApiResponse:
        r"""
        get_workflow_execution_download_urls(instance_id: str, workflow_execution_id: str, version: str = "1",
                                              amazon_advertising_api_advertiser_id: str = None,
                                              amazon_advertising_api_marketplace_id: str = None) -> ApiResponse

        Retrieves pre-signed URL for downloading workflow execution results (operationId: getWorkflowExecutionDownloadUrls)

        Path Parameters
            | **instanceId** (string) [required] The AMC instance ID
            | **workflowExecutionId** (string) [required] The workflow execution ID

        Headers
            | **Amazon-Advertising-API-ClientId** (string) [required] Sent from credentials
            | **Amazon-Advertising-API-AdvertiserId** (string) [required] The AMC Account ID
            | **Amazon-Advertising-API-MarketplaceId** (string) [required] The Marketplace ID

        Returns
            ApiResponse
                | **downloadUrls** (array)
                    | **url** (string)
                    | **expiresAt** (string)

        """
        media_type = f'application/vnd.amcworkflowexecutions.v{version}+json'
        headers = {"Accept": media_type, "Content-Type": media_type}
        if amazon_advertising_api_advertiser_id:
            headers['Amazon-Advertising-API-AdvertiserId'] = amazon_advertising_api_advertiser_id
        if amazon_advertising_api_marketplace_id:
            headers['Amazon-Advertising-API-MarketplaceId'] = amazon_advertising_api_marketplace_id
        path = fill_query_params(kwargs.pop('path'), instance_id, workflow_execution_id)
        params = dict(kwargs)
        return self._request(path, params=params, headers=headers)

    # Workflows

    @sp_endpoint('/amc/reporting/{}/workflows', method='GET', headers=[])
    def list_workflows(self, instance_id: str, version: str = "1", next_token: str = None,
                        amazon_advertising_api_advertiser_id: str = None,
                        amazon_advertising_api_marketplace_id: str = None,
                        **kwargs) -> ApiResponse:
        r"""
        list_workflows(instance_id: str, version: str = "1", next_token: str = None,
                        amazon_advertising_api_advertiser_id: str = None,
                        amazon_advertising_api_marketplace_id: str = None) -> ApiResponse

        Returns a list of workflows (operationId: listWorkflows)

        Path Parameters
            | **instanceId** (string) [required] The AMC instance ID

        Query Parameters
            | **nextToken** (string) [optional] Token to retrieve subsequent page of results

        Headers
            | **Amazon-Advertising-API-ClientId** (string) [required] Sent from credentials
            | **Amazon-Advertising-API-AdvertiserId** (string) [required] The AMC Account ID
            | **Amazon-Advertising-API-MarketplaceId** (string) [required] The Marketplace ID

        Returns
            ApiResponse
                | **workflows** (array)
                    | **workflowId** (string)
                    | **name** (string)
                    | **description** (string)
                    | **query** (string)
                    | **createdAt** (string)
                    | **updatedAt** (string)
                | **nextToken** (string)

        """
        media_type = f'application/vnd.amcworkflows.v{version}+json'
        headers = {"Accept": media_type, "Content-Type": media_type}
        if amazon_advertising_api_advertiser_id:
            headers['Amazon-Advertising-API-AdvertiserId'] = amazon_advertising_api_advertiser_id
        if amazon_advertising_api_marketplace_id:
            headers['Amazon-Advertising-API-MarketplaceId'] = amazon_advertising_api_marketplace_id
        path = fill_query_params(kwargs.pop('path'), instance_id)
        params = dict(kwargs)
        if next_token:
            params['nextToken'] = next_token
        return self._request(path, params=params, headers=headers)

    @sp_endpoint('/amc/reporting/{}/workflows', method='POST', headers=[])
    def create_workflow(self, instance_id: str, body: dict, version: str = "1",
                         amazon_advertising_api_advertiser_id: str = None,
                         amazon_advertising_api_marketplace_id: str = None,
                         **kwargs) -> ApiResponse:
        r"""
        create_workflow(instance_id: str, body: dict, version: str = "1",
                         amazon_advertising_api_advertiser_id: str = None,
                         amazon_advertising_api_marketplace_id: str = None) -> ApiResponse

        Creates a new workflow (operationId: createWorkflow)

        Path Parameters
            | **instanceId** (string) [required] The AMC instance ID

        Request Body (application/vnd.amcworkflows.v{version}+json)
            | **name** (string) [required]
            | **description** (string) [optional]
            | **query** (string) [required]

        Headers
            | **Amazon-Advertising-API-ClientId** (string) [required] Sent from credentials
            | **Amazon-Advertising-API-AdvertiserId** (string) [required] The AMC Account ID
            | **Amazon-Advertising-API-MarketplaceId** (string) [required] The Marketplace ID

        Returns
            ApiResponse
                | **workflowId** (string)
                | **name** (string)
                | **description** (string)
                | **query** (string)
                | **createdAt** (string)
                | **updatedAt** (string)

        """
        media_type = f'application/vnd.amcworkflows.v{version}+json'
        headers = {"Accept": media_type, "Content-Type": media_type}
        if amazon_advertising_api_advertiser_id:
            headers['Amazon-Advertising-API-AdvertiserId'] = amazon_advertising_api_advertiser_id
        if amazon_advertising_api_marketplace_id:
            headers['Amazon-Advertising-API-MarketplaceId'] = amazon_advertising_api_marketplace_id
        path = fill_query_params(kwargs.pop('path'), instance_id)
        params = dict(kwargs)
        return self._request(
            path,
            data=Utils.convert_body(body, False),
            params=params,
            headers=headers
        )

    @sp_endpoint('/amc/reporting/{}/workflows/{}', method='DELETE', headers=[])
    def delete_workflow(self, instance_id: str, workflow_id: str, version: str = "1",
                         amazon_advertising_api_advertiser_id: str = None,
                         amazon_advertising_api_marketplace_id: str = None,
                         **kwargs) -> ApiResponse:
        r"""
        delete_workflow(instance_id: str, workflow_id: str, version: str = "1",
                         amazon_advertising_api_advertiser_id: str = None,
                         amazon_advertising_api_marketplace_id: str = None) -> ApiResponse

        Deletes the requested workflow (operationId: deleteWorkflow)

        Path Parameters
            | **instanceId** (string) [required] The AMC instance ID
            | **workflowId** (string) [required] The workflow ID

        Headers
            | **Amazon-Advertising-API-ClientId** (string) [required] Sent from credentials
            | **Amazon-Advertising-API-AdvertiserId** (string) [required] The AMC Account ID
            | **Amazon-Advertising-API-MarketplaceId** (string) [required] The Marketplace ID

        Returns
            ApiResponse (empty on success)

        """
        media_type = f'application/vnd.amcworkflows.v{version}+json'
        headers = {"Accept": media_type, "Content-Type": media_type}
        if amazon_advertising_api_advertiser_id:
            headers['Amazon-Advertising-API-AdvertiserId'] = amazon_advertising_api_advertiser_id
        if amazon_advertising_api_marketplace_id:
            headers['Amazon-Advertising-API-MarketplaceId'] = amazon_advertising_api_marketplace_id
        path = fill_query_params(kwargs.pop('path'), instance_id, workflow_id)
        params = dict(kwargs)
        return self._request(path, params=params, headers=headers)

    @sp_endpoint('/amc/reporting/{}/workflows/{}', method='GET', headers=[])
    def get_workflow(self, instance_id: str, workflow_id: str, version: str = "1",
                      amazon_advertising_api_advertiser_id: str = None,
                      amazon_advertising_api_marketplace_id: str = None,
                      **kwargs) -> ApiResponse:
        r"""
        get_workflow(instance_id: str, workflow_id: str, version: str = "1",
                      amazon_advertising_api_advertiser_id: str = None,
                      amazon_advertising_api_marketplace_id: str = None) -> ApiResponse

        Gets the requested workflow (operationId: getWorkflow)

        Path Parameters
            | **instanceId** (string) [required] The AMC instance ID
            | **workflowId** (string) [required] The workflow ID

        Headers
            | **Amazon-Advertising-API-ClientId** (string) [required] Sent from credentials
            | **Amazon-Advertising-API-AdvertiserId** (string) [required] The AMC Account ID
            | **Amazon-Advertising-API-MarketplaceId** (string) [required] The Marketplace ID

        Returns
            ApiResponse
                | **workflowId** (string)
                | **name** (string)
                | **description** (string)
                | **query** (string)
                | **createdAt** (string)
                | **updatedAt** (string)

        """
        media_type = f'application/vnd.amcworkflows.v{version}+json'
        headers = {"Accept": media_type, "Content-Type": media_type}
        if amazon_advertising_api_advertiser_id:
            headers['Amazon-Advertising-API-AdvertiserId'] = amazon_advertising_api_advertiser_id
        if amazon_advertising_api_marketplace_id:
            headers['Amazon-Advertising-API-MarketplaceId'] = amazon_advertising_api_marketplace_id
        path = fill_query_params(kwargs.pop('path'), instance_id, workflow_id)
        params = dict(kwargs)
        return self._request(path, params=params, headers=headers)

    @sp_endpoint('/amc/reporting/{}/workflows/{}', method='PUT', headers=[])
    def update_workflow(self, instance_id: str, workflow_id: str, body: dict, version: str = "1",
                         amazon_advertising_api_advertiser_id: str = None,
                         amazon_advertising_api_marketplace_id: str = None,
                         **kwargs) -> ApiResponse:
        r"""
        update_workflow(instance_id: str, workflow_id: str, body: dict, version: str = "1",
                         amazon_advertising_api_advertiser_id: str = None,
                         amazon_advertising_api_marketplace_id: str = None) -> ApiResponse

        Updates the requested workflow (operationId: updateWorkflow)

        Path Parameters
            | **instanceId** (string) [required] The AMC instance ID
            | **workflowId** (string) [required] The workflow ID

        Request Body (application/vnd.amcworkflows.v{version}+json)
            | **name** (string) [optional]
            | **description** (string) [optional]
            | **query** (string) [optional]

        Headers
            | **Amazon-Advertising-API-ClientId** (string) [required] Sent from credentials
            | **Amazon-Advertising-API-AdvertiserId** (string) [required] The AMC Account ID
            | **Amazon-Advertising-API-MarketplaceId** (string) [required] The Marketplace ID

        Returns
            ApiResponse
                | **workflowId** (string)
                | **name** (string)
                | **description** (string)
                | **query** (string)
                | **createdAt** (string)
                | **updatedAt** (string)

        """
        media_type = f'application/vnd.amcworkflows.v{version}+json'
        headers = {"Accept": media_type, "Content-Type": media_type}
        if amazon_advertising_api_advertiser_id:
            headers['Amazon-Advertising-API-AdvertiserId'] = amazon_advertising_api_advertiser_id
        if amazon_advertising_api_marketplace_id:
            headers['Amazon-Advertising-API-MarketplaceId'] = amazon_advertising_api_marketplace_id
        path = fill_query_params(kwargs.pop('path'), instance_id, workflow_id)
        params = dict(kwargs)
        return self._request(
            path,
            data=Utils.convert_body(body, False),
            params=params,
            headers=headers
        )