from ad_api.base import Client, sp_endpoint, fill_query_params, ApiResponse, Utils


class RuleBasedAudiences(Client):
    r"""
    RuleBasedAudiences(account='default', marketplace: Marketplaces = Marketplaces.EU, credentials=None, debug=False)

    Amazon Marketing Cloud - Rule-Based Audiences

    Endpoints under ``/amc/audiences/...`` for managing query-based audiences
    and creating lookalike audiences.

    All endpoints require the ``Amazon-Advertising-API-ClientId`` header
    (sent automatically from ``client_id`` in credentials) and the
    ``Amazon-Marketing-Cloud-Audience-InstanceId`` header (from ``instance_id`` in credentials).

    The ``Amazon-Advertising-API-EntityId`` header is optional (from ``entity_id`` in credentials).
    """

    # Query-Based Audiences

    @sp_endpoint('/amc/audiences/query', method='GET', headers=[])
    def list_query_based_audiences(self, version: str = "1", next_token: str = None,
                                    max_results: int = 100,
                                    amazon_advertising_api_entity_id: str = None,
                                    amazon_marketing_cloud_audience_instance_id: str = None,
                                    **kwargs) -> ApiResponse:
        r"""
        list_query_based_audiences(version: str = "1", next_token: str = None,
                                    max_results: int = 100,
                                    amazon_advertising_api_entity_id: str = None,
                                    amazon_marketing_cloud_audience_instance_id: str = None) -> ApiResponse

        Returns a list of query-based audiences (operationId: getAllQueryBasedAudiences)

        Query Parameters
            | **nextToken** (string) [optional] Token to retrieve subsequent page of results
            | **maxResults** (integer) [optional] Limits the number of items to return (1-100, default 100)

        Headers
            | **Amazon-Advertising-API-ClientId** (string) [required] Sent from credentials
            | **Amazon-Advertising-API-EntityId** (string) [optional] From entity_id
            | **Amazon-Marketing-Cloud-Audience-InstanceId** (string) [required] From instance_id

        Returns
            ApiResponse
                | **audiences** (array)
                    | **audienceExecutionId** (string)
                    | **audienceName** (string)
                    | **audienceDescription** (string)
                    | **advertiserId** (string)
                    | **status** (string)
                    | **createdAt** (string)
                    | **updatedAt** (string)
                | **nextToken** (string)

        """
        media_type = f'application/vnd.amcquerybasedaudiences.v{version}+json'
        headers = {"Accept": media_type, "Content-Type": media_type}
        if amazon_advertising_api_entity_id:
            headers['Amazon-Advertising-API-EntityId'] = amazon_advertising_api_entity_id
        if amazon_marketing_cloud_audience_instance_id:
            headers['Amazon-Marketing-Cloud-Audience-InstanceId'] = amazon_marketing_cloud_audience_instance_id
        path = fill_query_params(kwargs.pop('path'))
        params = dict(kwargs)
        if next_token:
            params['nextToken'] = next_token
        if max_results:
            params['maxResults'] = max_results
        return self._request(path, params=params, headers=headers)

    @sp_endpoint('/amc/audiences/query', method='POST', headers=[])
    def create_query_based_audience(self, body: dict, version: str = "1",
                                     amazon_advertising_api_entity_id: str = None,
                                     amazon_marketing_cloud_audience_instance_id: str = None,
                                     **kwargs) -> ApiResponse:
        r"""
        create_query_based_audience(body: dict, version: str = "1",
                                     amazon_advertising_api_entity_id: str = None,
                                     amazon_marketing_cloud_audience_instance_id: str = None) -> ApiResponse

        Creates a new query-based audience (operationId: createQueryBasedAudience)

        Request Body (application/vnd.amcquerybasedaudiences.v{version}+json)
            | **audienceName** (string) [required]
            | **audienceDescription** (string) [optional]
            | **query** (string) [required]

        Headers
            | **Amazon-Advertising-API-ClientId** (string) [required] Sent from credentials
            | **Amazon-Advertising-API-EntityId** (string) [optional] From entity_id
            | **Amazon-Marketing-Cloud-Audience-InstanceId** (string) [required] From instance_id

        Returns
            ApiResponse
                | **audienceExecutionId** (string)
                | **audienceName** (string)
                | **audienceDescription** (string)
                | **advertiserId** (string)
                | **status** (string)
                | **createdAt** (string)
                | **updatedAt** (string)

        """
        media_type = f'application/vnd.amcquerybasedaudiences.v{version}+json'
        headers = {"Accept": media_type, "Content-Type": media_type}
        if amazon_advertising_api_entity_id:
            headers['Amazon-Advertising-API-EntityId'] = amazon_advertising_api_entity_id
        if amazon_marketing_cloud_audience_instance_id:
            headers['Amazon-Marketing-Cloud-Audience-InstanceId'] = amazon_marketing_cloud_audience_instance_id
        path = fill_query_params(kwargs.pop('path'))
        params = dict(kwargs)
        return self._request(
            path,
            data=Utils.convert_body(body, False),
            params=params,
            headers=headers
        )

    @sp_endpoint('/amc/audiences/query/{}', method='DELETE', headers=[])
    def delete_query_based_audience(self, audience_execution_id: str, version: str = "1",
                                     amazon_advertising_api_entity_id: str = None,
                                     amazon_marketing_cloud_audience_instance_id: str = None,
                                     **kwargs) -> ApiResponse:
        r"""
        delete_query_based_audience(audience_execution_id: str, version: str = "1",
                                     amazon_advertising_api_entity_id: str = None,
                                     amazon_marketing_cloud_audience_instance_id: str = None) -> ApiResponse

        Deletes the requested query-based audience (operationId: deleteQueryBasedAudience)

        Path Parameters
            | **audienceExecutionId** (string) [required] The audience execution ID

        Headers
            | **Amazon-Advertising-API-ClientId** (string) [required] Sent from credentials
            | **Amazon-Advertising-API-EntityId** (string) [optional] From entity_id
            | **Amazon-Marketing-Cloud-Audience-InstanceId** (string) [required] From instance_id

        Returns
            ApiResponse (empty on success)

        """
        media_type = f'application/vnd.amcquerybasedaudiences.v{version}+json'
        headers = {"Accept": media_type, "Content-Type": media_type}
        if amazon_advertising_api_entity_id:
            headers['Amazon-Advertising-API-EntityId'] = amazon_advertising_api_entity_id
        if amazon_marketing_cloud_audience_instance_id:
            headers['Amazon-Marketing-Cloud-Audience-InstanceId'] = amazon_marketing_cloud_audience_instance_id
        path = fill_query_params(kwargs.pop('path'), audience_execution_id)
        params = dict(kwargs)
        return self._request(path, params=params, headers=headers)

    @sp_endpoint('/amc/audiences/query/{}', method='GET', headers=[])
    def get_query_based_audience(self, audience_execution_id: str, version: str = "1",
                                  amazon_advertising_api_entity_id: str = None,
                                  amazon_marketing_cloud_audience_instance_id: str = None,
                                  **kwargs) -> ApiResponse:
        r"""
        get_query_based_audience(audience_execution_id: str, version: str = "1",
                                  amazon_advertising_api_entity_id: str = None,
                                  amazon_marketing_cloud_audience_instance_id: str = None) -> ApiResponse

        Gets the requested query-based audience (operationId: getQueryBasedAudience)

        Path Parameters
            | **audienceExecutionId** (string) [required] The audience execution ID

        Headers
            | **Amazon-Advertising-API-ClientId** (string) [required] Sent from credentials
            | **Amazon-Advertising-API-EntityId** (string) [optional] From entity_id
            | **Amazon-Marketing-Cloud-Audience-InstanceId** (string) [required] From instance_id

        Returns
            ApiResponse
                | **audienceExecutionId** (string)
                | **audienceName** (string)
                | **audienceDescription** (string)
                | **advertiserId** (string)
                | **status** (string)
                | **createdAt** (string)
                | **updatedAt** (string)

        """
        media_type = f'application/vnd.amcquerybasedaudiences.v{version}+json'
        headers = {"Accept": media_type, "Content-Type": media_type}
        if amazon_advertising_api_entity_id:
            headers['Amazon-Advertising-API-EntityId'] = amazon_advertising_api_entity_id
        if amazon_marketing_cloud_audience_instance_id:
            headers['Amazon-Marketing-Cloud-Audience-InstanceId'] = amazon_marketing_cloud_audience_instance_id
        path = fill_query_params(kwargs.pop('path'), audience_execution_id)
        params = dict(kwargs)
        return self._request(path, params=params, headers=headers)

    @sp_endpoint('/amc/audiences/query/{}', method='PUT', headers=[])
    def update_query_based_audience(self, audience_execution_id: str, body: dict, version: str = "1",
                                     amazon_advertising_api_entity_id: str = None,
                                     amazon_marketing_cloud_audience_instance_id: str = None,
                                     **kwargs) -> ApiResponse:
        r"""
        update_query_based_audience(audience_execution_id: str, body: dict, version: str = "1",
                                     amazon_advertising_api_entity_id: str = None,
                                     amazon_marketing_cloud_audience_instance_id: str = None) -> ApiResponse

        Updates the requested query-based audience (operationId: updateQueryBasedAudience)

        Path Parameters
            | **audienceExecutionId** (string) [required] The audience execution ID

        Request Body (application/vnd.amcquerybasedaudiences.v{version}+json)
            | **audienceName** (string) [optional]
            | **audienceDescription** (string) [optional]
            | **query** (string) [optional]

        Headers
            | **Amazon-Advertising-API-ClientId** (string) [required] Sent from credentials
            | **Amazon-Advertising-API-EntityId** (string) [optional] From entity_id
            | **Amazon-Marketing-Cloud-Audience-InstanceId** (string) [required] From instance_id

        Returns
            ApiResponse
                | **audienceExecutionId** (string)
                | **audienceName** (string)
                | **audienceDescription** (string)
                | **advertiserId** (string)
                | **status** (string)
                | **createdAt** (string)
                | **updatedAt** (string)

        """
        media_type = f'application/vnd.amcquerybasedaudiences.v{version}+json'
        headers = {"Accept": media_type, "Content-Type": media_type}
        if amazon_advertising_api_entity_id:
            headers['Amazon-Advertising-API-EntityId'] = amazon_advertising_api_entity_id
        if amazon_marketing_cloud_audience_instance_id:
            headers['Amazon-Marketing-Cloud-Audience-InstanceId'] = amazon_marketing_cloud_audience_instance_id
        path = fill_query_params(kwargs.pop('path'), audience_execution_id)
        params = dict(kwargs)
        return self._request(
            path,
            data=Utils.convert_body(body, False),
            params=params,
            headers=headers
        )

    # Lookalike Audiences

    @sp_endpoint('/amc/audiences/lookalike', method='POST', headers=[])
    def create_lookalike_audience(self, body: dict, version: str = "1",
                                   amazon_advertising_api_entity_id: str = None,
                                   amazon_marketing_cloud_audience_instance_id: str = None,
                                   **kwargs) -> ApiResponse:
        r"""
        create_lookalike_audience(body: dict, version: str = "1",
                                   amazon_advertising_api_entity_id: str = None,
                                   amazon_marketing_cloud_audience_instance_id: str = None) -> ApiResponse

        Creates a new lookalike audience (operationId: createLookalikeAudience)

        Request Body (application/vnd.amclookalikeaudiences.v{version}+json)
            | **audienceName** (string) [required]
            | **audienceDescription** (string) [optional]
            | **sourceAudienceExecutionId** (string) [required]
            | **lookalikeAudienceExpectedReach** (string) [required] MOST_SIMILAR, SIMILAR, BALANCED, BROAD, or MOST_BROAD
            | **refreshRateDays** (integer) [optional, deprecated] Ignored by service

        Headers
            | **Amazon-Advertising-API-ClientId** (string) [required] Sent from credentials
            | **Amazon-Advertising-API-EntityId** (string) [optional] From entity_id
            | **Amazon-Marketing-Cloud-Audience-InstanceId** (string) [required] From instance_id

        Returns
            ApiResponse
                | **audienceExecutionId** (string)
                | **audienceName** (string)
                | **audienceDescription** (string)
                | **sourceAudienceExecutionId** (string)
                | **lookalikeAudienceExpectedReach** (string)
                | **status** (string)
                | **createdAt** (string)
                | **updatedAt** (string)

        """
        media_type = f'application/vnd.amclookalikeaudiences.v{version}+json'
        headers = {"Accept": media_type, "Content-Type": media_type}
        if amazon_advertising_api_entity_id:
            headers['Amazon-Advertising-API-EntityId'] = amazon_advertising_api_entity_id
        if amazon_marketing_cloud_audience_instance_id:
            headers['Amazon-Marketing-Cloud-Audience-InstanceId'] = amazon_marketing_cloud_audience_instance_id
        path = fill_query_params(kwargs.pop('path'))
        params = dict(kwargs)
        return self._request(
            path,
            data=Utils.convert_body(body, False),
            params=params,
            headers=headers
        )