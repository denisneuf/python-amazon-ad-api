from ad_api.base import Client, sp_endpoint, fill_query_params, ApiResponse, Utils


class AdvertiserDataUpload(Client):
    r"""
    AdvertiserDataUpload(account='default', marketplace: Marketplaces = Marketplaces.EU, credentials=None, debug=False)

    Amazon Marketing Cloud - Advertiser Data Upload

    Endpoints under ``/amc/advertiserData/{instanceId}/...`` for managing
    advertiser data sets, columns, uploads, and user deletion requests.

    All endpoints require the ``Amazon-Advertising-API-ClientId`` header
    (sent automatically from ``client_id`` in credentials) and the
    ``Amazon-Advertising-API-AdvertiserId`` and ``Amazon-Advertising-API-MarketplaceId`` headers.

    Optional headers:
    - ``Amazon-Ads-AccountId`` from ``account_id`` in credentials
    - ``Amazon-Advertising-API-Scope`` from ``profile_id`` in credentials
    - ``x-amzn-service-name`` (reserved)
    - ``x-amzn-service-version`` (reserved)

    Request/response media types:
    - Data sets: ``application/vnd.amcadvertiserdata.v{version}+json``
    - Columns: ``application/vnd.amcadvertiserdata.v{version}+json``
    - Uploads: ``application/vnd.amcadvertiserdata.v{version}+json``
    - User deletion requests: ``application/vnd.amcuserdeletion.v{version}+json``
    """

    def _build_headers(self, version: str, media_type_prefix: str,
                        amazon_advertising_api_advertiser_id: str = None,
                        amazon_advertising_api_marketplace_id: str = None,
                        amazon_ads_account_id: str = None,
                        amazon_advertising_api_scope: str = None,
                        x_amzn_service_name: str = None,
                        x_amzn_service_version: str = None) -> dict:
        """Build common headers for ADU endpoints."""
        media_type = f'{media_type_prefix}.v{version}+json'
        headers = {"Accept": media_type, "Content-Type": media_type}
        if amazon_advertising_api_advertiser_id:
            headers['Amazon-Advertising-API-AdvertiserId'] = amazon_advertising_api_advertiser_id
        if amazon_advertising_api_marketplace_id:
            headers['Amazon-Advertising-API-MarketplaceId'] = amazon_advertising_api_marketplace_id
        if amazon_ads_account_id:
            headers['Amazon-Ads-AccountId'] = amazon_ads_account_id
        if amazon_advertising_api_scope:
            headers['Amazon-Advertising-API-Scope'] = amazon_advertising_api_scope
        if x_amzn_service_name:
            headers['x-amzn-service-name'] = x_amzn_service_name
        if x_amzn_service_version:
            headers['x-amzn-service-version'] = x_amzn_service_version
        return headers

    # Data Sets

    @sp_endpoint('/amc/advertiserData/{}/dataSets', method='POST', headers=[])
    def create_data_set(self, instance_id: str, body: dict, version: str = "1",
                         amazon_advertising_api_advertiser_id: str = None,
                         amazon_advertising_api_marketplace_id: str = None,
                         amazon_ads_account_id: str = None,
                         amazon_advertising_api_scope: str = None,
                         x_amzn_service_name: str = None,
                         x_amzn_service_version: str = None,
                         **kwargs) -> ApiResponse:
        r"""
        create_data_set(instance_id: str, body: dict, version: str = "1",
                         amazon_advertising_api_advertiser_id: str = None,
                         amazon_advertising_api_marketplace_id: str = None,
                         amazon_ads_account_id: str = None,
                         amazon_advertising_api_scope: str = None,
                         x_amzn_service_name: str = None,
                         x_amzn_service_version: str = None) -> ApiResponse

        Creates a new data set (operationId: CreateDataSet)

        Path Parameters
            | **instanceId** (string) [required] The AMC instance ID

        Request Body (application/vnd.amcadvertiserdata.v{version}+json)
            | **name** (string) [required]
            | **description** (string) [optional]
            | **tableName** (string) [required]
            | **columns** (array) [required] Array of column objects with name, type, etc.

        Headers
            | **Amazon-Advertising-API-ClientId** (string) [required] Sent from credentials
            | **Amazon-Advertising-API-AdvertiserId** (string) [required] The AMC Account ID
            | **Amazon-Advertising-API-MarketplaceId** (string) [required] The Marketplace ID
            | **Amazon-Ads-AccountId** (string) [optional] Global ads account ID
            | **Amazon-Advertising-API-Scope** (string) [optional] Profile ID
            | **x-amzn-service-name** (string) [optional] Reserved
            | **x-amzn-service-version** (string) [optional] Reserved

        Returns
            ApiResponse
                | **dataSetId** (string)
                | **name** (string)
                | **description** (string)
                | **tableName** (string)
                | **columns** (array)
                | **status** (string)
                | **createdAt** (string)
                | **updatedAt** (string)

        """
        headers = self._build_headers(
            version, 'application/vnd.amcadvertiserdata',
            amazon_advertising_api_advertiser_id,
            amazon_advertising_api_marketplace_id,
            amazon_ads_account_id,
            amazon_advertising_api_scope,
            x_amzn_service_name,
            x_amzn_service_version
        )
        path = fill_query_params(kwargs.pop('path'), instance_id)
        return self._request(
            path,
            data=Utils.convert_body(body, False),
            params=kwargs,
            headers=headers
        )

    @sp_endpoint('/amc/advertiserData/{}/dataSets/list', method='POST', headers=[])
    def list_data_sets(self, instance_id: str, body: dict = None, version: str = "1",
                        amazon_advertising_api_advertiser_id: str = None,
                        amazon_advertising_api_marketplace_id: str = None,
                        amazon_ads_account_id: str = None,
                        amazon_advertising_api_scope: str = None,
                        x_amzn_service_name: str = None,
                        x_amzn_service_version: str = None,
                        **kwargs) -> ApiResponse:
        r"""
        list_data_sets(instance_id: str, body: dict = None, version: str = "1",
                        amazon_advertising_api_advertiser_id: str = None,
                        amazon_advertising_api_marketplace_id: str = None,
                        amazon_ads_account_id: str = None,
                        amazon_advertising_api_scope: str = None,
                        x_amzn_service_name: str = None,
                        x_amzn_service_version: str = None) -> ApiResponse

        Returns a list of data sets (operationId: ListDataSets)

        Path Parameters
            | **instanceId** (string) [required] The AMC instance ID

        Request Body (application/vnd.amcadvertiserdata.v{version}+json) [optional]
            | **filters** (object) [optional]

        Headers
            | **Amazon-Advertising-API-ClientId** (string) [required] Sent from credentials
            | **Amazon-Advertising-API-AdvertiserId** (string) [required] The AMC Account ID
            | **Amazon-Advertising-API-MarketplaceId** (string) [required] The Marketplace ID
            | **Amazon-Ads-AccountId** (string) [optional] Global ads account ID
            | **Amazon-Advertising-API-Scope** (string) [optional] Profile ID
            | **x-amzn-service-name** (string) [optional] Reserved
            | **x-amzn-service-version** (string) [optional] Reserved

        Returns
            ApiResponse
                | **dataSets** (array)
                    | **dataSetId** (string)
                    | **name** (string)
                    | **description** (string)
                    | **tableName** (string)
                    | **status** (string)
                    | **createdAt** (string)
                    | **updatedAt** (string)
                | **nextToken** (string)

        """
        headers = self._build_headers(
            version, 'application/vnd.amcadvertiserdata',
            amazon_advertising_api_advertiser_id,
            amazon_advertising_api_marketplace_id,
            amazon_ads_account_id,
            amazon_advertising_api_scope,
            x_amzn_service_name,
            x_amzn_service_version
        )
        path = fill_query_params(kwargs.pop('path'), instance_id)
        return self._request(
            path,
            data=Utils.convert_body(body, False) if body else None,
            params=kwargs,
            headers=headers
        )

    @sp_endpoint('/amc/advertiserData/{}/dataSets/{}', method='DELETE', headers=[])
    def delete_data_set(self, instance_id: str, data_set_id: str, version: str = "1",
                         amazon_advertising_api_advertiser_id: str = None,
                         amazon_advertising_api_marketplace_id: str = None,
                         amazon_ads_account_id: str = None,
                         amazon_advertising_api_scope: str = None,
                         x_amzn_service_name: str = None,
                         x_amzn_service_version: str = None,
                         **kwargs) -> ApiResponse:
        r"""
        delete_data_set(instance_id: str, data_set_id: str, version: str = "1",
                         amazon_advertising_api_advertiser_id: str = None,
                         amazon_advertising_api_marketplace_id: str = None,
                         amazon_ads_account_id: str = None,
                         amazon_advertising_api_scope: str = None,
                         x_amzn_service_name: str = None,
                         x_amzn_service_version: str = None) -> ApiResponse

        Deletes the requested data set (operationId: DeleteDataSet)

        Path Parameters
            | **instanceId** (string) [required] The AMC instance ID
            | **dataSetId** (string) [required] The data set ID

        Headers
            | **Amazon-Advertising-API-ClientId** (string) [required] Sent from credentials
            | **Amazon-Advertising-API-AdvertiserId** (string) [required] The AMC Account ID
            | **Amazon-Advertising-API-MarketplaceId** (string) [required] The Marketplace ID
            | **Amazon-Ads-AccountId** (string) [optional] Global ads account ID
            | **Amazon-Advertising-API-Scope** (string) [optional] Profile ID
            | **x-amzn-service-name** (string) [optional] Reserved
            | **x-amzn-service-version** (string) [optional] Reserved

        Returns
            ApiResponse (empty on success)

        """
        headers = self._build_headers(
            version, 'application/vnd.amcadvertiserdata',
            amazon_advertising_api_advertiser_id,
            amazon_advertising_api_marketplace_id,
            amazon_ads_account_id,
            amazon_advertising_api_scope,
            x_amzn_service_name,
            x_amzn_service_version
        )
        path = fill_query_params(kwargs.pop('path'), instance_id, data_set_id)
        return self._request(path, params=kwargs, headers=headers)

    @sp_endpoint('/amc/advertiserData/{}/dataSets/{}', method='GET', headers=[])
    def get_data_set(self, instance_id: str, data_set_id: str, version: str = "1",
                      amazon_advertising_api_advertiser_id: str = None,
                      amazon_advertising_api_marketplace_id: str = None,
                      amazon_ads_account_id: str = None,
                      amazon_advertising_api_scope: str = None,
                      x_amzn_service_name: str = None,
                      x_amzn_service_version: str = None,
                      **kwargs) -> ApiResponse:
        r"""
        get_data_set(instance_id: str, data_set_id: str, version: str = "1",
                      amazon_advertising_api_advertiser_id: str = None,
                      amazon_advertising_api_marketplace_id: str = None,
                      amazon_ads_account_id: str = None,
                      amazon_advertising_api_scope: str = None,
                      x_amzn_service_name: str = None,
                      x_amzn_service_version: str = None) -> ApiResponse

        Gets the requested data set (operationId: GetDataSet)

        Path Parameters
            | **instanceId** (string) [required] The AMC instance ID
            | **dataSetId** (string) [required] The data set ID

        Headers
            | **Amazon-Advertising-API-ClientId** (string) [required] Sent from credentials
            | **Amazon-Advertising-API-AdvertiserId** (string) [required] The AMC Account ID
            | **Amazon-Advertising-API-MarketplaceId** (string) [required] The Marketplace ID
            | **Amazon-Ads-AccountId** (string) [optional] Global ads account ID
            | **Amazon-Advertising-API-Scope** (string) [optional] Profile ID
            | **x-amzn-service-name** (string) [optional] Reserved
            | **x-amzn-service-version** (string) [optional] Reserved

        Returns
            ApiResponse
                | **dataSetId** (string)
                | **name** (string)
                | **description** (string)
                | **tableName** (string)
                | **columns** (array)
                | **status** (string)
                | **createdAt** (string)
                | **updatedAt** (string)

        """
        headers = self._build_headers(
            version, 'application/vnd.amcadvertiserdata',
            amazon_advertising_api_advertiser_id,
            amazon_advertising_api_marketplace_id,
            amazon_ads_account_id,
            amazon_advertising_api_scope,
            x_amzn_service_name,
            x_amzn_service_version
        )
        path = fill_query_params(kwargs.pop('path'), instance_id, data_set_id)
        return self._request(path, params=kwargs, headers=headers)

    @sp_endpoint('/amc/advertiserData/{}/dataSets/{}', method='PUT', headers=[])
    def update_data_set(self, instance_id: str, data_set_id: str, body: dict, version: str = "1",
                         amazon_advertising_api_advertiser_id: str = None,
                         amazon_advertising_api_marketplace_id: str = None,
                         amazon_ads_account_id: str = None,
                         amazon_advertising_api_scope: str = None,
                         x_amzn_service_name: str = None,
                         x_amzn_service_version: str = None,
                         **kwargs) -> ApiResponse:
        r"""
        update_data_set(instance_id: str, data_set_id: str, body: dict, version: str = "1",
                         amazon_advertising_api_advertiser_id: str = None,
                         amazon_advertising_api_marketplace_id: str = None,
                         amazon_ads_account_id: str = None,
                         amazon_advertising_api_scope: str = None,
                         x_amzn_service_name: str = None,
                         x_amzn_service_version: str = None) -> ApiResponse

        Updates the requested data set (operationId: UpdateDataSet)

        Path Parameters
            | **instanceId** (string) [required] The AMC instance ID
            | **dataSetId** (string) [required] The data set ID

        Request Body (application/vnd.amcadvertiserdata.v{version}+json)
            | **name** (string) [optional]
            | **description** (string) [optional]
            | **tableName** (string) [optional]
            | **columns** (array) [optional]

        Headers
            | **Amazon-Advertising-API-ClientId** (string) [required] Sent from credentials
            | **Amazon-Advertising-API-AdvertiserId** (string) [required] The AMC Account ID
            | **Amazon-Advertising-API-MarketplaceId** (string) [required] The Marketplace ID
            | **Amazon-Ads-AccountId** (string) [optional] Global ads account ID
            | **Amazon-Advertising-API-Scope** (string) [optional] Profile ID
            | **x-amzn-service-name** (string) [optional] Reserved
            | **x-amzn-service-version** (string) [optional] Reserved

        Returns
            ApiResponse
                | **dataSetId** (string)
                | **name** (string)
                | **description** (string)
                | **tableName** (string)
                | **columns** (array)
                | **status** (string)
                | **createdAt** (string)
                | **updatedAt** (string)

        """
        headers = self._build_headers(
            version, 'application/vnd.amcadvertiserdata',
            amazon_advertising_api_advertiser_id,
            amazon_advertising_api_marketplace_id,
            amazon_ads_account_id,
            amazon_advertising_api_scope,
            x_amzn_service_name,
            x_amzn_service_version
        )
        path = fill_query_params(kwargs.pop('path'), instance_id, data_set_id)
        return self._request(
            path,
            data=Utils.convert_body(body, False),
            params=kwargs,
            headers=headers
        )

    # Columns

    @sp_endpoint('/amc/advertiserData/{}/dataSets/{}/columns', method='POST', headers=[])
    def add_column_to_data_set(self, instance_id: str, data_set_id: str, body: dict, version: str = "1",
                                amazon_advertising_api_advertiser_id: str = None,
                                amazon_advertising_api_marketplace_id: str = None,
                                amazon_ads_account_id: str = None,
                                amazon_advertising_api_scope: str = None,
                                x_amzn_service_name: str = None,
                                x_amzn_service_version: str = None,
                                **kwargs) -> ApiResponse:
        r"""
        add_column_to_data_set(instance_id: str, data_set_id: str, body: dict, version: str = "1",
                                amazon_advertising_api_advertiser_id: str = None,
                                amazon_advertising_api_marketplace_id: str = None,
                                amazon_ads_account_id: str = None,
                                amazon_advertising_api_scope: str = None,
                                x_amzn_service_name: str = None,
                                x_amzn_service_version: str = None) -> ApiResponse

        Adds a column to the data set (operationId: AddColumnToDataSet)

        Path Parameters
            | **instanceId** (string) [required] The AMC instance ID
            | **dataSetId** (string) [required] The data set ID

        Request Body (application/vnd.amcadvertiserdata.v{version}+json)
            | **name** (string) [required]
            | **type** (string) [required] e.g., STRING, LONG, DOUBLE, BOOLEAN, DATE
            | **description** (string) [optional]

        Headers
            | **Amazon-Advertising-API-ClientId** (string) [required] Sent from credentials
            | **Amazon-Advertising-API-AdvertiserId** (string) [required] The AMC Account ID
            | **Amazon-Advertising-API-MarketplaceId** (string) [required] The Marketplace ID
            | **Amazon-Ads-AccountId** (string) [optional] Global ads account ID
            | **Amazon-Advertising-API-Scope** (string) [optional] Profile ID
            | **x-amzn-service-name** (string) [optional] Reserved
            | **x-amzn-service-version** (string) [optional] Reserved

        Returns
            ApiResponse
                | **columnId** (string)
                | **name** (string)
                | **type** (string)
                | **description** (string)

        """
        headers = self._build_headers(
            version, 'application/vnd.amcadvertiserdata',
            amazon_advertising_api_advertiser_id,
            amazon_advertising_api_marketplace_id,
            amazon_ads_account_id,
            amazon_advertising_api_scope,
            x_amzn_service_name,
            x_amzn_service_version
        )
        path = fill_query_params(kwargs.pop('path'), instance_id, data_set_id)
        return self._request(
            path,
            data=Utils.convert_body(body, False),
            params=kwargs,
            headers=headers
        )

    @sp_endpoint('/amc/advertiserData/{}/dataSets/{}/columns/{}', method='DELETE', headers=[])
    def delete_column_from_data_set(self, instance_id: str, data_set_id: str, column_id: str, version: str = "1",
                                     amazon_advertising_api_advertiser_id: str = None,
                                     amazon_advertising_api_marketplace_id: str = None,
                                     amazon_ads_account_id: str = None,
                                     amazon_advertising_api_scope: str = None,
                                     x_amzn_service_name: str = None,
                                     x_amzn_service_version: str = None,
                                     **kwargs) -> ApiResponse:
        r"""
        delete_column_from_data_set(instance_id: str, data_set_id: str, column_id: str, version: str = "1",
                                     amazon_advertising_api_advertiser_id: str = None,
                                     amazon_advertising_api_marketplace_id: str = None,
                                     amazon_ads_account_id: str = None,
                                     amazon_advertising_api_scope: str = None,
                                     x_amzn_service_name: str = None,
                                     x_amzn_service_version: str = None) -> ApiResponse

        Deletes a column from the data set (operationId: DeleteColumnFromDataSet)

        Path Parameters
            | **instanceId** (string) [required] The AMC instance ID
            | **dataSetId** (string) [required] The data set ID
            | **columnId** (string) [required] The column ID

        Headers
            | **Amazon-Advertising-API-ClientId** (string) [required] Sent from credentials
            | **Amazon-Advertising-API-AdvertiserId** (string) [required] The AMC Account ID
            | **Amazon-Advertising-API-MarketplaceId** (string) [required] The Marketplace ID
            | **Amazon-Ads-AccountId** (string) [optional] Global ads account ID
            | **Amazon-Advertising-API-Scope** (string) [optional] Profile ID
            | **x-amzn-service-name** (string) [optional] Reserved
            | **x-amzn-service-version** (string) [optional] Reserved

        Returns
            ApiResponse (empty on success)

        """
        headers = self._build_headers(
            version, 'application/vnd.amcadvertiserdata',
            amazon_advertising_api_advertiser_id,
            amazon_advertising_api_marketplace_id,
            amazon_ads_account_id,
            amazon_advertising_api_scope,
            x_amzn_service_name,
            x_amzn_service_version
        )
        path = fill_query_params(kwargs.pop('path'), instance_id, data_set_id, column_id)
        return self._request(path, params=kwargs, headers=headers)

    @sp_endpoint('/amc/advertiserData/{}/dataSets/{}/columns/{}', method='PUT', headers=[])
    def update_column_in_data_set(self, instance_id: str, data_set_id: str, column_id: str, body: dict, version: str = "1",
                                   amazon_advertising_api_advertiser_id: str = None,
                                   amazon_advertising_api_marketplace_id: str = None,
                                   amazon_ads_account_id: str = None,
                                   amazon_advertising_api_scope: str = None,
                                   x_amzn_service_name: str = None,
                                   x_amzn_service_version: str = None,
                                   **kwargs) -> ApiResponse:
        r"""
        update_column_in_data_set(instance_id: str, data_set_id: str, column_id: str, body: dict, version: str = "1",
                                   amazon_advertising_api_advertiser_id: str = None,
                                   amazon_advertising_api_marketplace_id: str = None,
                                   amazon_ads_account_id: str = None,
                                   amazon_advertising_api_scope: str = None,
                                   x_amzn_service_name: str = None,
                                   x_amzn_service_version: str = None) -> ApiResponse

        Updates a column in the data set (operationId: UpdateColumnInDataSet)

        Path Parameters
            | **instanceId** (string) [required] The AMC instance ID
            | **dataSetId** (string) [required] The data set ID
            | **columnId** (string) [required] The column ID

        Request Body (application/vnd.amcadvertiserdata.v{version}+json)
            | **name** (string) [optional]
            | **type** (string) [optional]
            | **description** (string) [optional]

        Headers
            | **Amazon-Advertising-API-ClientId** (string) [required] Sent from credentials
            | **Amazon-Advertising-API-AdvertiserId** (string) [required] The AMC Account ID
            | **Amazon-Advertising-API-MarketplaceId** (string) [required] The Marketplace ID
            | **Amazon-Ads-AccountId** (string) [optional] Global ads account ID
            | **Amazon-Advertising-API-Scope** (string) [optional] Profile ID
            | **x-amzn-service-name** (string) [optional] Reserved
            | **x-amzn-service-version** (string) [optional] Reserved

        Returns
            ApiResponse
                | **columnId** (string)
                | **name** (string)
                | **type** (string)
                | **description** (string)

        """
        headers = self._build_headers(
            version, 'application/vnd.amcadvertiserdata',
            amazon_advertising_api_advertiser_id,
            amazon_advertising_api_marketplace_id,
            amazon_ads_account_id,
            amazon_advertising_api_scope,
            x_amzn_service_name,
            x_amzn_service_version
        )
        path = fill_query_params(kwargs.pop('path'), instance_id, data_set_id, column_id)
        return self._request(
            path,
            data=Utils.convert_body(body, False),
            params=kwargs,
            headers=headers
        )

    # Uploads

    @sp_endpoint('/amc/advertiserData/{}/dataSets/{}/uploads', method='GET', headers=[])
    def list_uploads(self, instance_id: str, data_set_id: str, version: str = "1", next_token: str = None,
                      amazon_advertising_api_advertiser_id: str = None,
                      amazon_advertising_api_marketplace_id: str = None,
                      amazon_ads_account_id: str = None,
                      amazon_advertising_api_scope: str = None,
                      x_amzn_service_name: str = None,
                      x_amzn_service_version: str = None,
                      **kwargs) -> ApiResponse:
        r"""
        list_uploads(instance_id: str, data_set_id: str, version: str = "1", next_token: str = None,
                      amazon_advertising_api_advertiser_id: str = None,
                      amazon_advertising_api_marketplace_id: str = None,
                      amazon_ads_account_id: str = None,
                      amazon_advertising_api_scope: str = None,
                      x_amzn_service_name: str = None,
                      x_amzn_service_version: str = None) -> ApiResponse

        Returns a list of uploads for the data set (operationId: ListUploads)

        Path Parameters
            | **instanceId** (string) [required] The AMC instance ID
            | **dataSetId** (string) [required] The data set ID

        Query Parameters
            | **nextToken** (string) [optional] Token to retrieve subsequent page of results

        Headers
            | **Amazon-Advertising-API-ClientId** (string) [required] Sent from credentials
            | **Amazon-Advertising-API-AdvertiserId** (string) [required] The AMC Account ID
            | **Amazon-Advertising-API-MarketplaceId** (string) [required] The Marketplace ID
            | **Amazon-Ads-AccountId** (string) [optional] Global ads account ID
            | **Amazon-Advertising-API-Scope** (string) [optional] Profile ID
            | **x-amzn-service-name** (string) [optional] Reserved
            | **x-amzn-service-version** (string) [optional] Reserved

        Returns
            ApiResponse
                | **uploads** (array)
                    | **uploadId** (string)
                    | **dataSetId** (string)
                    | **status** (string)
                    | **fileName** (string)
                    | **recordCount** (integer)
                    | **createdAt** (string)
                    | **updatedAt** (string)
                | **nextToken** (string)

        """
        headers = self._build_headers(
            version, 'application/vnd.amcadvertiserdata',
            amazon_advertising_api_advertiser_id,
            amazon_advertising_api_marketplace_id,
            amazon_ads_account_id,
            amazon_advertising_api_scope,
            x_amzn_service_name,
            x_amzn_service_version
        )
        path = fill_query_params(kwargs.pop('path'), instance_id, data_set_id)
        params = dict(kwargs)
        if next_token:
            params['nextToken'] = next_token
        return self._request(path, params=params, headers=headers)

    @sp_endpoint('/amc/advertiserData/{}/dataSets/{}/uploads', method='POST', headers=[])
    def create_upload(self, instance_id: str, data_set_id: str, body: dict, version: str = "1",
                       amazon_advertising_api_advertiser_id: str = None,
                       amazon_advertising_api_marketplace_id: str = None,
                       amazon_ads_account_id: str = None,
                       amazon_advertising_api_scope: str = None,
                       x_amzn_service_name: str = None,
                       x_amzn_service_version: str = None,
                       **kwargs) -> ApiResponse:
        r"""
        create_upload(instance_id: str, data_set_id: str, body: dict, version: str = "1",
                       amazon_advertising_api_advertiser_id: str = None,
                       amazon_advertising_api_marketplace_id: str = None,
                       amazon_ads_account_id: str = None,
                       amazon_advertising_api_scope: str = None,
                       x_amzn_service_name: str = None,
                       x_amzn_service_version: str = None) -> ApiResponse

        Creates a new upload (operationId: CreateUpload)

        Path Parameters
            | **instanceId** (string) [required] The AMC instance ID
            | **dataSetId** (string) [required] The data set ID

        Request Body (application/vnd.amcadvertiserdata.v{version}+json)
            | **fileName** (string) [required]
            | **fileUrl** (string) [required] Pre-signed S3 URL
            | **recordCount** (integer) [optional]

        Headers
            | **Amazon-Advertising-API-ClientId** (string) [required] Sent from credentials
            | **Amazon-Advertising-API-AdvertiserId** (string) [required] The AMC Account ID
            | **Amazon-Advertising-API-MarketplaceId** (string) [required] The Marketplace ID
            | **Amazon-Ads-AccountId** (string) [optional] Global ads account ID
            | **Amazon-Advertising-API-Scope** (string) [optional] Profile ID
            | **x-amzn-service-name** (string) [optional] Reserved
            | **x-amzn-service-version** (string) [optional] Reserved

        Returns
            ApiResponse
                | **uploadId** (string)
                | **dataSetId** (string)
                | **status** (string)
                | **fileName** (string)
                | **recordCount** (integer)
                | **createdAt** (string)
                | **updatedAt** (string)

        """
        headers = self._build_headers(
            version, 'application/vnd.amcadvertiserdata',
            amazon_advertising_api_advertiser_id,
            amazon_advertising_api_marketplace_id,
            amazon_ads_account_id,
            amazon_advertising_api_scope,
            x_amzn_service_name,
            x_amzn_service_version
        )
        path = fill_query_params(kwargs.pop('path'), instance_id, data_set_id)
        return self._request(
            path,
            data=Utils.convert_body(body, False),
            params=kwargs,
            headers=headers
        )

    @sp_endpoint('/amc/advertiserData/{}/dataSets/{}/uploads/{}', method='GET', headers=[])
    def get_upload(self, instance_id: str, data_set_id: str, upload_id: str, version: str = "1",
                    amazon_advertising_api_advertiser_id: str = None,
                    amazon_advertising_api_marketplace_id: str = None,
                    amazon_ads_account_id: str = None,
                    amazon_advertising_api_scope: str = None,
                    x_amzn_service_name: str = None,
                    x_amzn_service_version: str = None,
                    **kwargs) -> ApiResponse:
        r"""
        get_upload(instance_id: str, data_set_id: str, upload_id: str, version: str = "1",
                    amazon_advertising_api_advertiser_id: str = None,
                    amazon_advertising_api_marketplace_id: str = None,
                    amazon_ads_account_id: str = None,
                    amazon_advertising_api_scope: str = None,
                    x_amzn_service_name: str = None,
                    x_amzn_service_version: str = None) -> ApiResponse

        Gets the requested upload (operationId: GetUpload)

        Path Parameters
            | **instanceId** (string) [required] The AMC instance ID
            | **dataSetId** (string) [required] The data set ID
            | **uploadId** (string) [required] The upload ID

        Headers
            | **Amazon-Advertising-API-ClientId** (string) [required] Sent from credentials
            | **Amazon-Advertising-API-AdvertiserId** (string) [required] The AMC Account ID
            | **Amazon-Advertising-API-MarketplaceId** (string) [required] The Marketplace ID
            | **Amazon-Ads-AccountId** (string) [optional] Global ads account ID
            | **Amazon-Advertising-API-Scope** (string) [optional] Profile ID
            | **x-amzn-service-name** (string) [optional] Reserved
            | **x-amzn-service-version** (string) [optional] Reserved

        Returns
            ApiResponse
                | **uploadId** (string)
                | **dataSetId** (string)
                | **status** (string)
                | **fileName** (string)
                | **recordCount** (integer)
                | **createdAt** (string)
                | **updatedAt** (string)

        """
        headers = self._build_headers(
            version, 'application/vnd.amcadvertiserdata',
            amazon_advertising_api_advertiser_id,
            amazon_advertising_api_marketplace_id,
            amazon_ads_account_id,
            amazon_advertising_api_scope,
            x_amzn_service_name,
            x_amzn_service_version
        )
        path = fill_query_params(kwargs.pop('path'), instance_id, data_set_id, upload_id)
        return self._request(path, params=kwargs, headers=headers)

    # User Deletion Requests

    @sp_endpoint('/amc/advertiserData/{}/userDeletionRequests', method='POST', headers=[])
    def create_user_deletion_request(self, instance_id: str, body: dict, version: str = "1",
                                      amazon_advertising_api_advertiser_id: str = None,
                                      amazon_advertising_api_marketplace_id: str = None,
                                      amazon_ads_account_id: str = None,
                                      amazon_advertising_api_scope: str = None,
                                      x_amzn_service_name: str = None,
                                      x_amzn_service_version: str = None,
                                      **kwargs) -> ApiResponse:
        r"""
        create_user_deletion_request(instance_id: str, body: dict, version: str = "1",
                                      amazon_advertising_api_advertiser_id: str = None,
                                      amazon_advertising_api_marketplace_id: str = None,
                                      amazon_ads_account_id: str = None,
                                      amazon_advertising_api_scope: str = None,
                                      x_amzn_service_name: str = None,
                                      x_amzn_service_version: str = None) -> ApiResponse

        Creates a new user deletion request (operationId: CreateUserDeletionRequest)

        Path Parameters
            | **instanceId** (string) [required] The AMC instance ID

        Request Body (application/vnd.amcuserdeletion.v{version}+json)
            | **userIds** (array) [required] Array of user IDs to delete
            | **reason** (string) [optional]

        Headers
            | **Amazon-Advertising-API-ClientId** (string) [required] Sent from credentials
            | **Amazon-Advertising-API-AdvertiserId** (string) [required] The AMC Account ID
            | **Amazon-Advertising-API-MarketplaceId** (string) [required] The Marketplace ID
            | **Amazon-Ads-AccountId** (string) [optional] Global ads account ID
            | **Amazon-Advertising-API-Scope** (string) [optional] Profile ID
            | **x-amzn-service-name** (string) [optional] Reserved
            | **x-amzn-service-version** (string) [optional] Reserved

        Returns
            ApiResponse
                | **requestId** (string)
                | **userIds** (array)
                | **reason** (string)
                | **status** (string)
                | **createdAt** (string)
                | **updatedAt** (string)

        """
        headers = self._build_headers(
            version, 'application/vnd.amcuserdeletion',
            amazon_advertising_api_advertiser_id,
            amazon_advertising_api_marketplace_id,
            amazon_ads_account_id,
            amazon_advertising_api_scope,
            x_amzn_service_name,
            x_amzn_service_version
        )
        path = fill_query_params(kwargs.pop('path'), instance_id)
        return self._request(
            path,
            data=Utils.convert_body(body, False),
            params=kwargs,
            headers=headers
        )

    @sp_endpoint('/amc/advertiserData/{}/userDeletionRequests/list', method='POST', headers=[])
    def list_user_deletion_requests(self, instance_id: str, body: dict = None, version: str = "1",
                                     amazon_advertising_api_advertiser_id: str = None,
                                     amazon_advertising_api_marketplace_id: str = None,
                                     amazon_ads_account_id: str = None,
                                     amazon_advertising_api_scope: str = None,
                                     x_amzn_service_name: str = None,
                                     x_amzn_service_version: str = None,
                                     **kwargs) -> ApiResponse:
        r"""
        list_user_deletion_requests(instance_id: str, body: dict = None, version: str = "1",
                                     amazon_advertising_api_advertiser_id: str = None,
                                     amazon_advertising_api_marketplace_id: str = None,
                                     amazon_ads_account_id: str = None,
                                     amazon_advertising_api_scope: str = None,
                                     x_amzn_service_name: str = None,
                                     x_amzn_service_version: str = None) -> ApiResponse

        Returns a list of user deletion requests (operationId: ListUserDeletionRequests)

        Path Parameters
            | **instanceId** (string) [required] The AMC instance ID

        Request Body (application/vnd.amcuserdeletion.v{version}+json) [optional]
            | **filters** (object) [optional]

        Headers
            | **Amazon-Advertising-API-ClientId** (string) [required] Sent from credentials
            | **Amazon-Advertising-API-AdvertiserId** (string) [required] The AMC Account ID
            | **Amazon-Advertising-API-MarketplaceId** (string) [required] The Marketplace ID
            | **Amazon-Ads-AccountId** (string) [optional] Global ads account ID
            | **Amazon-Advertising-API-Scope** (string) [optional] Profile ID
            | **x-amzn-service-name** (string) [optional] Reserved
            | **x-amzn-service-version** (string) [optional] Reserved

        Returns
            ApiResponse
                | **requests** (array)
                    | **requestId** (string)
                    | **userIds** (array)
                    | **reason** (string)
                    | **status** (string)
                    | **createdAt** (string)
                    | **updatedAt** (string)
                | **nextToken** (string)

        """
        headers = self._build_headers(
            version, 'application/vnd.amcuserdeletion',
            amazon_advertising_api_advertiser_id,
            amazon_advertising_api_marketplace_id,
            amazon_ads_account_id,
            amazon_advertising_api_scope,
            x_amzn_service_name,
            x_amzn_service_version
        )
        path = fill_query_params(kwargs.pop('path'), instance_id)
        return self._request(
            path,
            data=Utils.convert_body(body, False) if body else None,
            params=kwargs,
            headers=headers
        )

    @sp_endpoint('/amc/advertiserData/{}/userDeletionRequests/{}', method='GET', headers=[])
    def get_user_deletion_request(self, instance_id: str, request_id: str, version: str = "1",
                                   amazon_advertising_api_advertiser_id: str = None,
                                   amazon_advertising_api_marketplace_id: str = None,
                                   amazon_ads_account_id: str = None,
                                   amazon_advertising_api_scope: str = None,
                                   x_amzn_service_name: str = None,
                                   x_amzn_service_version: str = None,
                                   **kwargs) -> ApiResponse:
        r"""
        get_user_deletion_request(instance_id: str, request_id: str, version: str = "1",
                                   amazon_advertising_api_advertiser_id: str = None,
                                   amazon_advertising_api_marketplace_id: str = None,
                                   amazon_ads_account_id: str = None,
                                   amazon_advertising_api_scope: str = None,
                                   x_amzn_service_name: str = None,
                                   x_amzn_service_version: str = None) -> ApiResponse

        Gets the requested user deletion request (operationId: GetUserDeletionRequest)

        Path Parameters
            | **instanceId** (string) [required] The AMC instance ID
            | **requestId** (string) [required] The request ID

        Headers
            | **Amazon-Advertising-API-ClientId** (string) [required] Sent from credentials
            | **Amazon-Advertising-API-AdvertiserId** (string) [required] The AMC Account ID
            | **Amazon-Advertising-API-MarketplaceId** (string) [required] The Marketplace ID
            | **Amazon-Ads-AccountId** (string) [optional] Global ads account ID
            | **Amazon-Advertising-API-Scope** (string) [optional] Profile ID
            | **x-amzn-service-name** (string) [optional] Reserved
            | **x-amzn-service-version** (string) [optional] Reserved

        Returns
            ApiResponse
                | **requestId** (string)
                | **userIds** (array)
                | **reason** (string)
                | **status** (string)
                | **createdAt** (string)
                | **updatedAt** (string)

        """
        headers = self._build_headers(
            version, 'application/vnd.amcuserdeletion',
            amazon_advertising_api_advertiser_id,
            amazon_advertising_api_marketplace_id,
            amazon_ads_account_id,
            amazon_advertising_api_scope,
            x_amzn_service_name,
            x_amzn_service_version
        )
        path = fill_query_params(kwargs.pop('path'), instance_id, request_id)
        return self._request(path, params=kwargs, headers=headers)
