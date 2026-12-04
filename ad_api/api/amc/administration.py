from ad_api.base import Client, sp_endpoint, fill_query_params, ApiResponse, Utils


class Administration(Client):
    r"""
    Administration(account='default', marketplace: Marketplaces = Marketplaces.EU, credentials=None, debug=False)

    Amazon Marketing Cloud - Administration

    Endpoints under ``/amc/...`` for managing AMC accounts and instances.

    All endpoints require the ``Amazon-Advertising-API-ClientId`` header
    (sent automatically from ``client_id`` in credentials).

    The request/response media type is ``application/vnd.amcaudiencesconnections.v{version}+json``.
    """

    @sp_endpoint('/amc/accounts', method='GET', headers=[])
    def list_accounts(self, version: str = "1", next_token: str = None, **kwargs) -> ApiResponse:
        r"""
        list_accounts(version: str = "1", next_token: str = None) -> ApiResponse

        Get a list of AMC Accounts (operationId: AmcpLinkListAmcAccounts)

        Query Parameters
            | **nextToken** (string) [optional] Token to retrieve subsequent page of results

        Headers
            | **Amazon-Advertising-API-ClientId** (string) [required] Sent from credentials

        Returns
            ApiResponse
                | **amcAccounts** (array)
                    | **amcAccountId** (string)
                    | **amcInstanceId** (string)
                    | **instanceName** (string)
                    | **region** (string)
                    | **status** (string)
                    | **createdTime** (string)
                    | **updatedTime** (string)
                | **nextToken** (string)

        """
        media_type = f'application/vnd.amcaudiencesconnections.v{version}+json'
        headers = {"Accept": media_type, "Content-Type": media_type}
        path = kwargs.pop('path')
        params = dict(kwargs)
        if next_token:
            params['nextToken'] = next_token
        return self._request(path, params=params, headers=headers)

    @sp_endpoint('/amc/instances', method='GET', headers=[])
    def list_instances(self, version: str = "1", next_token: str = None, **kwargs) -> ApiResponse:
        r"""
        list_instances(version: str = "1", next_token: str = None) -> ApiResponse

        Gets information about all AMC instances (operationId: listInstances)

        Query Parameters
            | **nextToken** (string) [optional] Token to retrieve subsequent page of results

        Headers
            | **Amazon-Advertising-API-ClientId** (string) [required] Sent from credentials

        Returns
            ApiResponse
                | **instances** (array)
                    | **instanceId** (string)
                    | **instanceName** (string)
                    | **region** (string)
                    | **status** (string)
                    | **createdTime** (string)
                    | **updatedTime** (string)
                | **nextToken** (string)

        """
        media_type = f'application/vnd.amcaudiencesconnections.v{version}+json'
        headers = {"Accept": media_type, "Content-Type": media_type}
        path = kwargs.pop('path')
        params = dict(kwargs)
        if next_token:
            params['nextToken'] = next_token
        return self._request(path, params=params, headers=headers)

    @sp_endpoint('/amc/instances', method='POST', headers=[])
    def create_instance(self, body: dict, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        create_instance(body: dict, version: str = "1") -> ApiResponse

        Creates a new AMC instance (operationId: createInstance)

        Body Parameters
            | **instanceName** (string) [required] The name of the AMC instance
            | **region** (string) [required] The region for the AMC instance
            | **customerAwsAccountId** (string) [optional] Customer's AWS account ID
            | **customerAwsAccountExternalId** (string) [optional] External ID for customer's AWS account

        Headers
            | **Amazon-Advertising-API-ClientId** (string) [required] Sent from credentials

        Returns
            ApiResponse
                | **instanceId** (string)
                | **instanceName** (string)
                | **region** (string)
                | **status** (string)
                | **createdTime** (string)
                | **updatedTime** (string)

        """
        media_type = f'application/vnd.amcaudiencesconnections.v{version}+json'
        headers = {"Accept": media_type, "Content-Type": media_type}
        path = kwargs.pop('path')
        params = dict(kwargs)
        return self._request(path, data=Utils.convert_body(body, False), params=params, headers=headers)

    @sp_endpoint('/amc/instances/{}', method='DELETE', headers=[])
    def delete_instance(self, instance_id: str, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        delete_instance(instance_id: str, version: str = "1") -> ApiResponse

        Deletes the requested AMC instance (operationId: deleteInstance)

        Path Parameters
            | **instanceId** (string) [required] The AMC instance ID

        Headers
            | **Amazon-Advertising-API-ClientId** (string) [required] Sent from credentials

        Returns
            ApiResponse (empty on success)

        """
        media_type = f'application/vnd.amcaudiencesconnections.v{version}+json'
        headers = {"Accept": media_type, "Content-Type": media_type}
        path = fill_query_params(kwargs.pop('path'), instance_id)
        params = dict(kwargs)
        return self._request(path, params=params, headers=headers)

    @sp_endpoint('/amc/instances/{}', method='GET', headers=[])
    def get_instance(self, instance_id: str, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        get_instance(instance_id: str, version: str = "1") -> ApiResponse

        Gets information about the requested AMC instance (operationId: getInstance)

        Path Parameters
            | **instanceId** (string) [required] The AMC instance ID

        Headers
            | **Amazon-Advertising-API-ClientId** (string) [required] Sent from credentials

        Returns
            ApiResponse
                | **instanceId** (string)
                | **instanceName** (string)
                | **region** (string)
                | **status** (string)
                | **createdTime** (string)
                | **updatedTime** (string)
                | **customerAwsAccountId** (string)
                | **customerAwsAccountExternalId** (string)

        """
        media_type = f'application/vnd.amcaudiencesconnections.v{version}+json'
        headers = {"Accept": media_type, "Content-Type": media_type}
        path = fill_query_params(kwargs.pop('path'), instance_id)
        params = dict(kwargs)
        return self._request(path, params=params, headers=headers)

    @sp_endpoint('/amc/instances/{}', method='PUT', headers=[])
    def update_instance(self, instance_id: str, body: dict, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        update_instance(instance_id: str, body: dict, version: str = "1") -> ApiResponse

        Updates the requested AMC instance (operationId: updateInstance)

        Path Parameters
            | **instanceId** (string) [required] The AMC instance ID

        Body Parameters
            | **instanceName** (string) [optional] The name of the AMC instance
            | **customerAwsAccountId** (string) [optional] Customer's AWS account ID
            | **customerAwsAccountExternalId** (string) [optional] External ID for customer's AWS account

        Headers
            | **Amazon-Advertising-API-ClientId** (string) [required] Sent from credentials

        Returns
            ApiResponse
                | **instanceId** (string)
                | **instanceName** (string)
                | **region** (string)
                | **status** (string)
                | **createdTime** (string)
                | **updatedTime** (string)

        """
        media_type = f'application/vnd.amcaudiencesconnections.v{version}+json'
        headers = {"Accept": media_type, "Content-Type": media_type}
        path = fill_query_params(kwargs.pop('path'), instance_id)
        params = dict(kwargs)
        return self._request(path, data=Utils.convert_body(body, False), params=params, headers=headers)

    @sp_endpoint('/amc/instances/{}/advertisers', method='GET', headers=[])
    def get_instance_advertisers(self, instance_id: str, version: str = "1", next_token: str = None, **kwargs) -> ApiResponse:
        r"""
        get_instance_advertisers(instance_id: str, version: str = "1", next_token: str = None) -> ApiResponse

        Gets advertisers information about the requested AMC instance (operationId: getInstanceAdvertisers)

        Path Parameters
            | **instanceId** (string) [required] The AMC instance ID

        Query Parameters
            | **nextToken** (string) [optional] Token to retrieve subsequent page of results

        Headers
            | **Amazon-Advertising-API-ClientId** (string) [required] Sent from credentials

        Returns
            ApiResponse
                | **advertisers** (array)
                    | **advertiserId** (string)
                    | **advertiserName** (string)
                    | **marketplaceId** (string)
                    | **status** (string)
                | **nextToken** (string)

        """
        media_type = f'application/vnd.amcaudiencesconnections.v{version}+json'
        headers = {"Accept": media_type, "Content-Type": media_type}
        path = fill_query_params(kwargs.pop('path'), instance_id)
        params = dict(kwargs)
        if next_token:
            params['nextToken'] = next_token
        return self._request(path, params=params, headers=headers)

    @sp_endpoint('/amc/instances/{}/advertisers/updates', method='GET', headers=[])
    def list_advertiser_updates(self, instance_id: str, version: str = "1", next_token: str = None, **kwargs) -> ApiResponse:
        r"""
        list_advertiser_updates(instance_id: str, version: str = "1", next_token: str = None) -> ApiResponse

        Lists advertiser updates for the requested AMC instance (operationId: listAdvertiserUpdates)

        Path Parameters
            | **instanceId** (string) [required] The AMC instance ID

        Query Parameters
            | **nextToken** (string) [optional] Token to retrieve subsequent page of results

        Headers
            | **Amazon-Advertising-API-ClientId** (string) [required] Sent from credentials

        Returns
            ApiResponse
                | **updates** (array)
                    | **updateId** (string)
                    | **advertiserId** (string)
                    | **status** (string)
                    | **createdTime** (string)
                | **nextToken** (string)

        """
        media_type = f'application/vnd.amcaudiencesconnections.v{version}+json'
        headers = {"Accept": media_type, "Content-Type": media_type}
        path = fill_query_params(kwargs.pop('path'), instance_id)
        params = dict(kwargs)
        if next_token:
            params['nextToken'] = next_token
        return self._request(path, params=params, headers=headers)

    @sp_endpoint('/amc/instances/{}/advertisers/updates', method='POST', headers=[])
    def create_advertiser_update(self, instance_id: str, body: dict, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        create_advertiser_update(instance_id: str, body: dict, version: str = "1") -> ApiResponse

        Creates a new advertiser update for the requested AMC instance (operationId: createAdvertiserUpdate)

        Path Parameters
            | **instanceId** (string) [required] The AMC instance ID

        Body Parameters
            | **advertiserId** (string) [required] The advertiser ID
            | **marketplaceId** (string) [required] The marketplace ID

        Headers
            | **Amazon-Advertising-API-ClientId** (string) [required] Sent from credentials

        Returns
            ApiResponse
                | **updateId** (string)
                | **advertiserId** (string)
                | **status** (string)
                | **createdTime** (string)

        """
        media_type = f'application/vnd.amcaudiencesconnections.v{version}+json'
        headers = {"Accept": media_type, "Content-Type": media_type}
        path = fill_query_params(kwargs.pop('path'), instance_id)
        params = dict(kwargs)
        return self._request(path, data=Utils.convert_body(body, False), params=params, headers=headers)

    @sp_endpoint('/amc/instances/{}/advertisers/updates/{}', method='GET', headers=[])
    def get_advertiser_update(self, instance_id: str, update_id: str, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        get_advertiser_update(instance_id: str, update_id: str, version: str = "1") -> ApiResponse

        Gets the requested advertiser update for the requested AMC instance (operationId: getAdvertiserUpdate)

        Path Parameters
            | **instanceId** (string) [required] The AMC instance ID
            | **updateId** (string) [required] The advertiser update ID

        Headers
            | **Amazon-Advertising-API-ClientId** (string) [required] Sent from credentials

        Returns
            ApiResponse
                | **updateId** (string)
                | **advertiserId** (string)
                | **marketplaceId** (string)
                | **status** (string)
                | **createdTime** (string)
                | **completedTime** (string)

        """
        media_type = f'application/vnd.amcaudiencesconnections.v{version}+json'
        headers = {"Accept": media_type, "Content-Type": media_type}
        path = fill_query_params(kwargs.pop('path'), instance_id, update_id)
        params = dict(kwargs)
        return self._request(path, params=params, headers=headers)

    @sp_endpoint('/amc/instances/{}/collaboration', method='GET', headers=[])
    def get_instance_collaboration(self, instance_id: str, version: str = "1",
                                    amazon_advertising_api_advertiser_id: str = None,
                                    amazon_advertising_api_marketplace_id: str = None,
                                    **kwargs) -> ApiResponse:
        r"""
        get_instance_collaboration(instance_id: str, version: str = "1",
                                    amazon_advertising_api_advertiser_id: str = None,
                                    amazon_advertising_api_marketplace_id: str = None) -> ApiResponse

        Gets the collaboration metadata for the requested AMC instance (operationId: getInstanceCollaboration)

        Path Parameters
            | **instanceId** (string) [required] The AMC instance ID

        Headers
            | **Amazon-Advertising-API-ClientId** (string) [required] Sent from credentials
            | **Amazon-Advertising-API-AdvertiserId** (string) [required] The AMC Account ID
            | **Amazon-Advertising-API-MarketplaceId** (string) [required] The Marketplace ID

        Returns
            ApiResponse
                | **collaborationId** (string)
                | **collaborationArn** (string)
                | **status** (string)
                | **createdTime** (string)

        """
        media_type = f'application/vnd.amcaudiencesconnections.v{version}+json'
        headers = {"Accept": media_type, "Content-Type": media_type}
        if amazon_advertising_api_advertiser_id:
            headers['Amazon-Advertising-API-AdvertiserId'] = amazon_advertising_api_advertiser_id
        if amazon_advertising_api_marketplace_id:
            headers['Amazon-Advertising-API-MarketplaceId'] = amazon_advertising_api_marketplace_id
        path = fill_query_params(kwargs.pop('path'), instance_id)
        params = dict(kwargs)
        return self._request(path, params=params, headers=headers)

    @sp_endpoint('/amc/instances/{}/collaboration/idmappingtables', method='POST', headers=[])
    def create_collaboration_id_mapping_table(self, instance_id: str, body: dict, version: str = "1",
                                               amazon_advertising_api_advertiser_id: str = None,
                                               amazon_advertising_api_marketplace_id: str = None,
                                               **kwargs) -> ApiResponse:
        r"""
        create_collaboration_id_mapping_table(instance_id: str, body: dict, version: str = "1",
                                               amazon_advertising_api_advertiser_id: str = None,
                                               amazon_advertising_api_marketplace_id: str = None) -> ApiResponse

        Creates an ID Mapping Table in the requested AMC instance collaboration and starts the job to populate the table (operationId: createCollaborationIdMappingTable)

        Path Parameters
            | **instanceId** (string) [required] The AMC instance ID

        Body Parameters
            | **name** (string) [required] The name of the ID mapping table
            | **sourceIdNamespace** (string) [required] The source ID namespace
            | **targetIdNamespace** (string) [required] The target ID namespace
            | **sourceIdColumnName** (string) [required] The source ID column name
            | **targetIdColumnName** (string) [required] The target ID column name

        Headers
            | **Amazon-Advertising-API-ClientId** (string) [required] Sent from credentials
            | **Amazon-Advertising-API-AdvertiserId** (string) [required] The AMC Account ID
            | **Amazon-Advertising-API-MarketplaceId** (string) [required] The Marketplace ID

        Returns
            ApiResponse
                | **idMappingTableId** (string)
                | **trackingId** (string)
                | **status** (string)

        """
        media_type = f'application/vnd.amcaudiencesconnections.v{version}+json'
        headers = {"Accept": media_type, "Content-Type": media_type}
        if amazon_advertising_api_advertiser_id:
            headers['Amazon-Advertising-API-AdvertiserId'] = amazon_advertising_api_advertiser_id
        if amazon_advertising_api_marketplace_id:
            headers['Amazon-Advertising-API-MarketplaceId'] = amazon_advertising_api_marketplace_id
        path = fill_query_params(kwargs.pop('path'), instance_id)
        params = dict(kwargs)
        return self._request(path, data=Utils.convert_body(body, False), params=params, headers=headers)

    @sp_endpoint('/amc/instances/{}/collaboration/idmappingtables/list', method='POST', headers=[])
    def list_collaboration_id_mapping_tables(self, instance_id: str, body: dict = None, version: str = "1",
                                              amazon_advertising_api_advertiser_id: str = None,
                                              amazon_advertising_api_marketplace_id: str = None,
                                              **kwargs) -> ApiResponse:
        r"""
        list_collaboration_id_mapping_tables(instance_id: str, body: dict = None, version: str = "1",
                                              amazon_advertising_api_advertiser_id: str = None,
                                              amazon_advertising_api_marketplace_id: str = None) -> ApiResponse

        Lists the ID mapping tables in the collaboration in the requested AMC instance (operationId: listCollaborationIdMappingTables)

        Path Parameters
            | **instanceId** (string) [required] The AMC instance ID

        Body Parameters
            | **nextToken** (string) [optional] Token to retrieve subsequent page of results
            | **maxResults** (integer) [optional] Maximum number of results to return

        Headers
            | **Amazon-Advertising-API-ClientId** (string) [required] Sent from credentials
            | **Amazon-Advertising-API-AdvertiserId** (string) [required] The AMC Account ID
            | **Amazon-Advertising-API-MarketplaceId** (string) [required] The Marketplace ID

        Returns
            ApiResponse
                | **idMappingTables** (array)
                    | **idMappingTableId** (string)
                    | **name** (string)
                    | **sourceIdNamespace** (string)
                    | **targetIdNamespace** (string)
                    | **status** (string)
                    | **createdTime** (string)
                | **nextToken** (string)

        """
        media_type = f'application/vnd.amcaudiencesconnections.v{version}+json'
        headers = {"Accept": media_type, "Content-Type": media_type}
        if amazon_advertising_api_advertiser_id:
            headers['Amazon-Advertising-API-AdvertiserId'] = amazon_advertising_api_advertiser_id
        if amazon_advertising_api_marketplace_id:
            headers['Amazon-Advertising-API-MarketplaceId'] = amazon_advertising_api_marketplace_id
        path = fill_query_params(kwargs.pop('path'), instance_id)
        params = dict(kwargs)
        return self._request(path, data=Utils.convert_body(body or {}, False), params=params, headers=headers)

    @sp_endpoint('/amc/instances/{}/collaboration/idmappingtables/{}', method='DELETE', headers=[])
    def delete_collaboration_id_mapping_table(self, instance_id: str, id_mapping_table_id: str, version: str = "1",
                                               amazon_advertising_api_advertiser_id: str = None,
                                               amazon_advertising_api_marketplace_id: str = None,
                                               **kwargs) -> ApiResponse:
        r"""
        delete_collaboration_id_mapping_table(instance_id: str, id_mapping_table_id: str, version: str = "1",
                                               amazon_advertising_api_advertiser_id: str = None,
                                               amazon_advertising_api_marketplace_id: str = None) -> ApiResponse

        Deletes the given ID Mapping Table in the collaboration for the requested AMC instance (operationId: deleteCollaborationIdMappingTable)

        Path Parameters
            | **instanceId** (string) [required] The AMC instance ID
            | **idMappingTableId** (string) [required] The ID mapping table ID

        Headers
            | **Amazon-Advertising-API-ClientId** (string) [required] Sent from credentials
            | **Amazon-Advertising-API-AdvertiserId** (string) [required] The AMC Account ID
            | **Amazon-Advertising-API-MarketplaceId** (string) [required] The Marketplace ID

        Returns
            ApiResponse (empty on success)

        """
        media_type = f'application/vnd.amcaudiencesconnections.v{version}+json'
        headers = {"Accept": media_type, "Content-Type": media_type}
        if amazon_advertising_api_advertiser_id:
            headers['Amazon-Advertising-API-AdvertiserId'] = amazon_advertising_api_advertiser_id
        if amazon_advertising_api_marketplace_id:
            headers['Amazon-Advertising-API-MarketplaceId'] = amazon_advertising_api_marketplace_id
        path = fill_query_params(kwargs.pop('path'), instance_id, id_mapping_table_id)
        params = dict(kwargs)
        return self._request(path, params=params, headers=headers)

    @sp_endpoint('/amc/instances/{}/collaboration/idmappingtables/{}/jobTracker/{}', method='GET', headers=[])
    def get_collaboration_id_mapping_job_for_tracking_id(self, instance_id: str, id_mapping_table_id: str, tracking_id: str, version: str = "1",
                                                          amazon_advertising_api_advertiser_id: str = None,
                                                          amazon_advertising_api_marketplace_id: str = None,
                                                          **kwargs) -> ApiResponse:
        r"""
        get_collaboration_id_mapping_job_for_tracking_id(instance_id: str, id_mapping_table_id: str, tracking_id: str, version: str = "1",
                                                          amazon_advertising_api_advertiser_id: str = None,
                                                          amazon_advertising_api_marketplace_id: str = None) -> ApiResponse

        Retrieves the ID mapping workflow job associated to the tracking ID (operationId: getCollaborationIdMappingJobForTrackingId)

        Path Parameters
            | **instanceId** (string) [required] The AMC instance ID
            | **idMappingTableId** (string) [required] The ID mapping table ID
            | **trackingId** (string) [required] The tracking ID

        Headers
            | **Amazon-Advertising-API-ClientId** (string) [required] Sent from credentials
            | **Amazon-Advertising-API-AdvertiserId** (string) [required] The AMC Account ID
            | **Amazon-Advertising-API-MarketplaceId** (string) [required] The Marketplace ID

        Returns
            ApiResponse
                | **jobId** (string)
                | **trackingId** (string)
                | **status** (string)
                | **createdTime** (string)
                | **completedTime** (string)
                | **errorMessage** (string)

        """
        media_type = f'application/vnd.amcaudiencesconnections.v{version}+json'
        headers = {"Accept": media_type, "Content-Type": media_type}
        if amazon_advertising_api_advertiser_id:
            headers['Amazon-Advertising-API-AdvertiserId'] = amazon_advertising_api_advertiser_id
        if amazon_advertising_api_marketplace_id:
            headers['Amazon-Advertising-API-MarketplaceId'] = amazon_advertising_api_marketplace_id
        path = fill_query_params(kwargs.pop('path'), instance_id, id_mapping_table_id, tracking_id)
        params = dict(kwargs)
        return self._request(path, params=params, headers=headers)

    @sp_endpoint('/amc/instances/{}/collaboration/idmappingtables/{}/jobs/list', method='POST', headers=[])
    def list_collaboration_id_mapping_jobs(self, instance_id: str, id_mapping_table_id: str, body: dict = None, version: str = "1",
                                            amazon_advertising_api_advertiser_id: str = None,
                                            amazon_advertising_api_marketplace_id: str = None,
                                            **kwargs) -> ApiResponse:
        r"""
        list_collaboration_id_mapping_jobs(instance_id: str, id_mapping_table_id: str, body: dict = None, version: str = "1",
                                            amazon_advertising_api_advertiser_id: str = None,
                                            amazon_advertising_api_marketplace_id: str = None) -> ApiResponse

        Lists the ID mapping jobs associated to the ID mapping table (operationId: listCollaborationIdMappingJobs)

        Path Parameters
            | **instanceId** (string) [required] The AMC instance ID
            | **idMappingTableId** (string) [required] The ID mapping table ID

        Body Parameters
            | **nextToken** (string) [optional] Token to retrieve subsequent page of results
            | **maxResults** (integer) [optional] Maximum number of results to return

        Headers
            | **Amazon-Advertising-API-ClientId** (string) [required] Sent from credentials
            | **Amazon-Advertising-API-AdvertiserId** (string) [required] The AMC Account ID
            | **Amazon-Advertising-API-MarketplaceId** (string) [required] The Marketplace ID

        Returns
            ApiResponse
                | **jobs** (array)
                    | **jobId** (string)
                    | **trackingId** (string)
                    | **status** (string)
                    | **createdTime** (string)
                    | **completedTime** (string)
                | **nextToken** (string)

        """
        media_type = f'application/vnd.amcaudiencesconnections.v{version}+json'
        headers = {"Accept": media_type, "Content-Type": media_type}
        if amazon_advertising_api_advertiser_id:
            headers['Amazon-Advertising-API-AdvertiserId'] = amazon_advertising_api_advertiser_id
        if amazon_advertising_api_marketplace_id:
            headers['Amazon-Advertising-API-MarketplaceId'] = amazon_advertising_api_marketplace_id
        path = fill_query_params(kwargs.pop('path'), instance_id, id_mapping_table_id)
        params = dict(kwargs)
        return self._request(path, data=Utils.convert_body(body or {}, False), params=params, headers=headers)

    @sp_endpoint('/amc/instances/{}/collaboration/idmappingtables/{}/jobs/{}', method='GET', headers=[])
    def get_collaboration_id_mapping_job(self, instance_id: str, id_mapping_table_id: str, job_id: str, version: str = "1",
                                          amazon_advertising_api_advertiser_id: str = None,
                                          amazon_advertising_api_marketplace_id: str = None,
                                          **kwargs) -> ApiResponse:
        r"""
        get_collaboration_id_mapping_job(instance_id: str, id_mapping_table_id: str, job_id: str, version: str = "1",
                                          amazon_advertising_api_advertiser_id: str = None,
                                          amazon_advertising_api_marketplace_id: str = None) -> ApiResponse

        Gets the ID mapping job metadata for the requested AMC instance (operationId: getCollaborationIdMappingJob)

        Path Parameters
            | **instanceId** (string) [required] The AMC instance ID
            | **idMappingTableId** (string) [required] The ID mapping table ID
            | **jobId** (string) [required] The job ID

        Headers
            | **Amazon-Advertising-API-ClientId** (string) [required] Sent from credentials
            | **Amazon-Advertising-API-AdvertiserId** (string) [required] The AMC Account ID
            | **Amazon-Advertising-API-MarketplaceId** (string) [required] The Marketplace ID

        Returns
            ApiResponse
                | **jobId** (string)
                | **trackingId** (string)
                | **status** (string)
                | **createdTime** (string)
                | **completedTime** (string)
                | **errorMessage** (string)

        """
        media_type = f'application/vnd.amcaudiencesconnections.v{version}+json'
        headers = {"Accept": media_type, "Content-Type": media_type}
        if amazon_advertising_api_advertiser_id:
            headers['Amazon-Advertising-API-AdvertiserId'] = amazon_advertising_api_advertiser_id
        if amazon_advertising_api_marketplace_id:
            headers['Amazon-Advertising-API-MarketplaceId'] = amazon_advertising_api_marketplace_id
        path = fill_query_params(kwargs.pop('path'), instance_id, id_mapping_table_id, job_id)
        params = dict(kwargs)
        return self._request(path, params=params, headers=headers)

    @sp_endpoint('/amc/instances/{}/collaboration/idmappingtables/{}/refresh', method='POST', headers=[])
    def refresh_collaboration_id_mapping_table(self, instance_id: str, id_mapping_table_id: str, version: str = "1",
                                                amazon_advertising_api_advertiser_id: str = None,
                                                amazon_advertising_api_marketplace_id: str = None,
                                                **kwargs) -> ApiResponse:
        r"""
        refresh_collaboration_id_mapping_table(instance_id: str, id_mapping_table_id: str, version: str = "1",
                                                amazon_advertising_api_advertiser_id: str = None,
                                                amazon_advertising_api_marketplace_id: str = None) -> ApiResponse

        Refreshes the data in the given ID Mapping Table in the collaboration for the requested AMC instance (operationId: refreshCollaborationIdMappingTable)

        Path Parameters
            | **instanceId** (string) [required] The AMC instance ID
            | **idMappingTableId** (string) [required] The ID mapping table ID

        Headers
            | **Amazon-Advertising-API-ClientId** (string) [required] Sent from credentials
            | **Amazon-Advertising-API-AdvertiserId** (string) [required] The AMC Account ID
            | **Amazon-Advertising-API-MarketplaceId** (string) [required] The Marketplace ID

        Returns
            ApiResponse
                | **trackingId** (string)
                | **status** (string)

        """
        media_type = f'application/vnd.amcaudiencesconnections.v{version}+json'
        headers = {"Accept": media_type, "Content-Type": media_type}
        if amazon_advertising_api_advertiser_id:
            headers['Amazon-Advertising-API-AdvertiserId'] = amazon_advertising_api_advertiser_id
        if amazon_advertising_api_marketplace_id:
            headers['Amazon-Advertising-API-MarketplaceId'] = amazon_advertising_api_marketplace_id
        path = fill_query_params(kwargs.pop('path'), instance_id, id_mapping_table_id)
        params = dict(kwargs)
        return self._request(path, params=params, headers=headers)

    @sp_endpoint('/amc/instances/{}/collaboration/idnamespaces/list', method='POST', headers=[])
    def list_collaboration_id_namespaces(self, instance_id: str, body: dict = None, version: str = "1",
                                          amazon_advertising_api_advertiser_id: str = None,
                                          amazon_advertising_api_marketplace_id: str = None,
                                          **kwargs) -> ApiResponse:
        r"""
        list_collaboration_id_namespaces(instance_id: str, body: dict = None, version: str = "1",
                                          amazon_advertising_api_advertiser_id: str = None,
                                          amazon_advertising_api_marketplace_id: str = None) -> ApiResponse

        Lists the ID namespaces associated to the collaboration in the requested AMC instance (operationId: listCollaborationIdNamespaces)

        Path Parameters
            | **instanceId** (string) [required] The AMC instance ID

        Body Parameters
            | **nextToken** (string) [optional] Token to retrieve subsequent page of results
            | **maxResults** (integer) [optional] Maximum number of results to return

        Headers
            | **Amazon-Advertising-API-ClientId** (string) [required] Sent from credentials
            | **Amazon-Advertising-API-AdvertiserId** (string) [required] The AMC Account ID
            | **Amazon-Advertising-API-MarketplaceId** (string) [required] The Marketplace ID

        Returns
            ApiResponse
                | **idNamespaces** (array)
                    | **idNamespace** (string)
                    | **idNamespaceType** (string)
                | **nextToken** (string)

        """
        media_type = f'application/vnd.amcaudiencesconnections.v{version}+json'
        headers = {"Accept": media_type, "Content-Type": media_type}
        if amazon_advertising_api_advertiser_id:
            headers['Amazon-Advertising-API-AdvertiserId'] = amazon_advertising_api_advertiser_id
        if amazon_advertising_api_marketplace_id:
            headers['Amazon-Advertising-API-MarketplaceId'] = amazon_advertising_api_marketplace_id
        path = fill_query_params(kwargs.pop('path'), instance_id)
        params = dict(kwargs)
        return self._request(path, data=Utils.convert_body(body or {}, False), params=params, headers=headers)

    @sp_endpoint('/amc/instances/{}/collaborations', method='POST', headers=[])
    def create_collaboration(self, instance_id: str, body: dict, version: str = "1",
                              amazon_advertising_api_advertiser_id: str = None,
                              amazon_advertising_api_marketplace_id: str = None,
                              **kwargs) -> ApiResponse:
        r"""
        create_collaboration(instance_id: str, body: dict, version: str = "1",
                              amazon_advertising_api_advertiser_id: str = None,
                              amazon_advertising_api_marketplace_id: str = None) -> ApiResponse

        Creates a collaboration in AWS Clean Rooms for this AMC instance (operationId: createCollaboration)

        Path Parameters
            | **instanceId** (string) [required] The AMC instance ID

        Body Parameters
            | **name** (string) [required] The name of the collaboration
            | **description** (string) [optional] Description of the collaboration
            | **memberships** (array) [required] Array of membership objects

        Headers
            | **Amazon-Advertising-API-ClientId** (string) [required] Sent from credentials
            | **Amazon-Advertising-API-AdvertiserId** (string) [required] The AMC Account ID
            | **Amazon-Advertising-API-MarketplaceId** (string) [required] The Marketplace ID

        Returns
            ApiResponse
                | **collaborationId** (string)
                | **collaborationArn** (string)
                | **name** (string)
                | **status** (string)
                | **createdTime** (string)

        """
        media_type = f'application/vnd.amcaudiencesconnections.v{version}+json'
        headers = {"Accept": media_type, "Content-Type": media_type}
        if amazon_advertising_api_advertiser_id:
            headers['Amazon-Advertising-API-AdvertiserId'] = amazon_advertising_api_advertiser_id
        if amazon_advertising_api_marketplace_id:
            headers['Amazon-Advertising-API-MarketplaceId'] = amazon_advertising_api_marketplace_id
        path = fill_query_params(kwargs.pop('path'), instance_id)
        params = dict(kwargs)
        return self._request(path, data=Utils.convert_body(body, False), params=params, headers=headers)

    @sp_endpoint('/amc/instances/{}/collaborations/{}/acrCustomer', method='PUT', headers=[])
    def update_collaboration_customer(self, instance_id: str, collaboration_id: str, body: dict, version: str = "1",
                                       amazon_advertising_api_advertiser_id: str = None,
                                       amazon_advertising_api_marketplace_id: str = None,
                                       **kwargs) -> ApiResponse:
        r"""
        update_collaboration_customer(instance_id: str, collaboration_id: str, body: dict, version: str = "1",
                                       amazon_advertising_api_advertiser_id: str = None,
                                       amazon_advertising_api_marketplace_id: str = None) -> ApiResponse

        Update customer member in the collaboration (operationId: updateCollaborationCustomer)

        Path Parameters
            | **instanceId** (string) [required] The AMC instance ID
            | **collaborationId** (string) [required] The collaboration ID

        Body Parameters
            | **queryLogStatus** (string) [required] Query log status (ENABLED/DISABLED)

        Headers
            | **Amazon-Advertising-API-ClientId** (string) [required] Sent from credentials
            | **Amazon-Advertising-API-AdvertiserId** (string) [required] The AMC Account ID
            | **Amazon-Advertising-API-MarketplaceId** (string) [required] The Marketplace ID

        Returns
            ApiResponse
                | **collaborationId** (string)
                | **queryLogStatus** (string)

        """
        media_type = f'application/vnd.amcaudiencesconnections.v{version}+json'
        headers = {"Accept": media_type, "Content-Type": media_type}
        if amazon_advertising_api_advertiser_id:
            headers['Amazon-Advertising-API-AdvertiserId'] = amazon_advertising_api_advertiser_id
        if amazon_advertising_api_marketplace_id:
            headers['Amazon-Advertising-API-MarketplaceId'] = amazon_advertising_api_marketplace_id
        path = fill_query_params(kwargs.pop('path'), instance_id, collaboration_id)
        params = dict(kwargs)
        return self._request(path, data=Utils.convert_body(body, False), params=params, headers=headers)

    @sp_endpoint('/amc/instances/{}/collaborations/{}/acrCustomerPartners', method='POST', headers=[])
    def add_collaboration_customer_partners(self, instance_id: str, collaboration_id: str, body: dict, version: str = "1",
                                             amazon_advertising_api_advertiser_id: str = None,
                                             amazon_advertising_api_marketplace_id: str = None,
                                             **kwargs) -> ApiResponse:
        r"""
        add_collaboration_customer_partners(instance_id: str, collaboration_id: str, body: dict, version: str = "1",
                                             amazon_advertising_api_advertiser_id: str = None,
                                             amazon_advertising_api_marketplace_id: str = None) -> ApiResponse

        Add one or more customer partners to the collaboration (operationId: addCollaborationCustomerPartners)

        Path Parameters
            | **instanceId** (string) [required] The AMC instance ID
            | **collaborationId** (string) [required] The collaboration ID

        Body Parameters
            | **partners** (array) [required] Array of partner objects with accountId and permissions

        Headers
            | **Amazon-Advertising-API-ClientId** (string) [required] Sent from credentials
            | **Amazon-Advertising-API-AdvertiserId** (string) [required] The AMC Account ID
            | **Amazon-Advertising-API-MarketplaceId** (string) [required] The Marketplace ID

        Returns
            ApiResponse
                | **partners** (array)
                    | **acrCustomerPartnerId** (string)
                    | **accountId** (string)
                    | **permissions** (array)

        """
        media_type = f'application/vnd.amcaudiencesconnections.v{version}+json'
        headers = {"Accept": media_type, "Content-Type": media_type}
        if amazon_advertising_api_advertiser_id:
            headers['Amazon-Advertising-API-AdvertiserId'] = amazon_advertising_api_advertiser_id
        if amazon_advertising_api_marketplace_id:
            headers['Amazon-Advertising-API-MarketplaceId'] = amazon_advertising_api_marketplace_id
        path = fill_query_params(kwargs.pop('path'), instance_id, collaboration_id)
        params = dict(kwargs)
        return self._request(path, data=Utils.convert_body(body, False), params=params, headers=headers)

    @sp_endpoint('/amc/instances/{}/collaborations/{}/acrCustomerPartners', method='PUT', headers=[])
    def update_collaboration_customer_partners(self, instance_id: str, collaboration_id: str, body: dict, version: str = "1",
                                                amazon_advertising_api_advertiser_id: str = None,
                                                amazon_advertising_api_marketplace_id: str = None,
                                                **kwargs) -> ApiResponse:
        r"""
        update_collaboration_customer_partners(instance_id: str, collaboration_id: str, body: dict, version: str = "1",
                                                amazon_advertising_api_advertiser_id: str = None,
                                                amazon_advertising_api_marketplace_id: str = None) -> ApiResponse

        Update one or more customer partners in the collaboration (operationId: updateCollaborationCustomerPartners)

        Path Parameters
            | **instanceId** (string) [required] The AMC instance ID
            | **collaborationId** (string) [required] The collaboration ID

        Body Parameters
            | **partners** (array) [required] Array of partner objects with acrCustomerPartnerId and updated fields

        Headers
            | **Amazon-Advertising-API-ClientId** (string) [required] Sent from credentials
            | **Amazon-Advertising-API-AdvertiserId** (string) [required] The AMC Account ID
            | **Amazon-Advertising-API-MarketplaceId** (string) [required] The Marketplace ID

        Returns
            ApiResponse
                | **partners** (array)
                    | **acrCustomerPartnerId** (string)
                    | **accountId** (string)
                    | **permissions** (array)

        """
        media_type = f'application/vnd.amcaudiencesconnections.v{version}+json'
        headers = {"Accept": media_type, "Content-Type": media_type}
        if amazon_advertising_api_advertiser_id:
            headers['Amazon-Advertising-API-AdvertiserId'] = amazon_advertising_api_advertiser_id
        if amazon_advertising_api_marketplace_id:
            headers['Amazon-Advertising-API-MarketplaceId'] = amazon_advertising_api_marketplace_id
        path = fill_query_params(kwargs.pop('path'), instance_id, collaboration_id)
        params = dict(kwargs)
        return self._request(path, data=Utils.convert_body(body, False), params=params, headers=headers)

    @sp_endpoint('/amc/instances/{}/collaborations/{}/acrCustomerPartners/{}', method='DELETE', headers=[])
    def delete_collaboration_customer_partner(self, instance_id: str, collaboration_id: str, acr_customer_partner_id: str, version: str = "1",
                                               amazon_advertising_api_advertiser_id: str = None,
                                               amazon_advertising_api_marketplace_id: str = None,
                                               **kwargs) -> ApiResponse:
        r"""
        delete_collaboration_customer_partner(instance_id: str, collaboration_id: str, acr_customer_partner_id: str, version: str = "1",
                                               amazon_advertising_api_advertiser_id: str = None,
                                               amazon_advertising_api_marketplace_id: str = None) -> ApiResponse

        Delete the requested customer partner in the collaboration (operationId: deleteCollaborationCustomerPartner)

        Path Parameters
            | **instanceId** (string) [required] The AMC instance ID
            | **collaborationId** (string) [required] The collaboration ID
            | **acrCustomerPartnerId** (string) [required] The customer partner ID

        Headers
            | **Amazon-Advertising-API-ClientId** (string) [required] Sent from credentials
            | **Amazon-Advertising-API-AdvertiserId** (string) [required] The AMC Account ID
            | **Amazon-Advertising-API-MarketplaceId** (string) [required] The Marketplace ID

        Returns
            ApiResponse (empty on success)

        """
        media_type = f'application/vnd.amcaudiencesconnections.v{version}+json'
        headers = {"Accept": media_type, "Content-Type": media_type}
        if amazon_advertising_api_advertiser_id:
            headers['Amazon-Advertising-API-AdvertiserId'] = amazon_advertising_api_advertiser_id
        if amazon_advertising_api_marketplace_id:
            headers['Amazon-Advertising-API-MarketplaceId'] = amazon_advertising_api_marketplace_id
        path = fill_query_params(kwargs.pop('path'), instance_id, collaboration_id, acr_customer_partner_id)
        params = dict(kwargs)
        return self._request(path, params=params, headers=headers)

    @sp_endpoint('/amc/instances/{}/updateCustomerAwsAccount', method='POST', headers=[])
    def update_instance_customer_aws_account(self, instance_id: str, body: dict, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        update_instance_customer_aws_account(instance_id: str, body: dict, version: str = "1") -> ApiResponse

        Updates customer's AWS account metadata in the requested AMC instance (operationId: updateInstanceCustomerAwsAccountMetadata)

        Path Parameters
            | **instanceId** (string) [required] The AMC instance ID

        Body Parameters
            | **customerAwsAccountId** (string) [required] Customer's AWS account ID
            | **customerAwsAccountExternalId** (string) [required] External ID for customer's AWS account

        Headers
            | **Amazon-Advertising-API-ClientId** (string) [required] Sent from credentials

        Returns
            ApiResponse
                | **instanceId** (string)
                | **customerAwsAccountId** (string)
                | **customerAwsAccountExternalId** (string)

        """
        media_type = f'application/vnd.amcaudiencesconnections.v{version}+json'
        headers = {"Accept": media_type, "Content-Type": media_type}
        path = fill_query_params(kwargs.pop('path'), instance_id)
        params = dict(kwargs)
        return self._request(path, data=Utils.convert_body(body, False), params=params, headers=headers)