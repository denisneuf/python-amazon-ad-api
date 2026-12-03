from ad_api.base import Client, sp_endpoint, fill_query_params, ApiResponse, Utils


class CustomModels(Client):
    r"""
    CustomModels(account='default', marketplace: Marketplaces = Marketplaces.EU, credentials=None, debug=False)

    Amazon Marketing Cloud - Custom Models (Rule-based Audiences)

    Endpoints under ``/amc/models/v1/...`` for managing trained models, input channels,
    modeled datasets, data exports, and inference jobs.

    All endpoints require the ``Amazon-Marketing-Cloud-InstanceId`` query parameter
    and the ``Amazon-Advertising-API-ClientId`` header (sent automatically from
    ``client_id`` in credentials).

    The request/response media type is ``application/vnd.amcmodelbasedaudience.v1+json``.

    """


    @sp_endpoint('/amc/models/v1/mlDataExports', method='POST', headers=['Amazon-Ads-AccountId'])
    def create_ml_data_export(self, body: dict, amazon_marketing_cloud_instance_id: str, version: str = "1", selector=None, **kwargs) -> ApiResponse:
        r"""
        create_ml_data_export(body: dict, amazon_marketing_cloud_instance_id: str, version: str = "1", selector=None) -> ApiResponse

        Creates workflow to export ML data for model-based audiences (operationId: CreateMlDataExport)

        Query Parameters
            | **Amazon-Marketing-Cloud-InstanceId** (string) [required] AMC instance identifier

        Request Body (application/vnd.amcmodelbasedaudience.v{version}+json)
            | **dataType** (string) [required]
            | **inferenceJobId** (string) [required]
            | **trainedModelId** (string) [required]

        Headers
            | **Amazon-Advertising-API-ClientId** (string) [required] Sent from credentials
            | **Amazon-Advertising-API-Scope** (string) [optional] From profile_id
            | **Amazon-Ads-AccountId** (string) [optional] From account_id

        Returns
            ApiResponse
                | **mlDataExportId** (string)

        """
        media_type = f'application/vnd.amcmodelbasedaudience.v{version}+json'
        headers = {"Accept": media_type, "Content-Type": media_type}
        path = kwargs.pop('path')
        params = dict(kwargs)
        params['Amazon-Marketing-Cloud-InstanceId'] = amazon_marketing_cloud_instance_id
        if selector:
            params['selector'] = selector
        return self._request(
            path,
            data=Utils.convert_body(body, False),
            params=params,
            headers=headers
        )

    @sp_endpoint('/amc/models/v1/mlDataExports/list', method='POST', headers=['Amazon-Ads-AccountId'])
    def list_ml_data_exports(self, amazon_marketing_cloud_instance_id: str, version: str = "1", max_results: int = 100, next_token: str = None, selector=None, **kwargs) -> ApiResponse:
        r"""
        list_ml_data_exports(amazon_marketing_cloud_instance_id: str, version: str = "1", max_results: int = 100, next_token: str = None, selector=None) -> ApiResponse

        List MlDataExport metadata (operationId: ListMlDataExports)

        Query Parameters
            | **Amazon-Marketing-Cloud-InstanceId** (string) [required] AMC instance identifier
            | **maxResults** (integer) [optional] Min 1, max 100. Default 100
            | **nextToken** (string) [optional] Token to retrieve subsequent page

        Headers
            | **Amazon-Advertising-API-ClientId** (string) [required] Sent from credentials
            | **Amazon-Ads-AccountId** (string) [optional] From account_id

        Returns
            ApiResponse
                | **mlDataExports** (array) List of export metadata

        """
        media_type = f'application/vnd.amcmodelbasedaudience.v{version}+json'
        headers = {"Accept": media_type, "Content-Type": media_type}
        path = kwargs.pop('path')
        params = dict(kwargs)
        params['Amazon-Marketing-Cloud-InstanceId'] = amazon_marketing_cloud_instance_id
        params['maxResults'] = max_results
        if next_token:
            params['nextToken'] = next_token
        if selector:
            params['selector'] = selector
        return self._request(
            path,
            data=None,
            params=params,
            headers=headers
        )

    @sp_endpoint('/amc/models/v1/mlDataExports/{}', method='GET', headers=['Amazon-Ads-AccountId'])
    def get_ml_data_export(self, ml_data_export_id: str, amazon_marketing_cloud_instance_id: str, version: str = "1", selector=None, **kwargs) -> ApiResponse:
        r"""
        get_ml_data_export(ml_data_export_id: str, amazon_marketing_cloud_instance_id: str, version: str = "1", selector=None) -> ApiResponse

        Get MlDataExport metadata for a given mlDataExportId (operationId: GetMlDataExport)

        Path Parameters
            | **mlDataExportId** (string) [required] ML data export identifier

        Query Parameters
            | **Amazon-Marketing-Cloud-InstanceId** (string) [required] AMC instance identifier

        Headers
            | **Amazon-Advertising-API-ClientId** (string) [required] Sent from credentials
            | **Amazon-Ads-AccountId** (string) [optional] From account_id

        Returns
            ApiResponse
                | **mlDataExport** (object) ML data export metadata

        """
        media_type = f'application/vnd.amcmodelbasedaudience.v{version}+json'
        headers = {"Accept": media_type, "Content-Type": media_type}
        path = fill_query_params(kwargs.pop('path'), ml_data_export_id)
        params = dict(kwargs)
        params['Amazon-Marketing-Cloud-InstanceId'] = amazon_marketing_cloud_instance_id
        if selector:
            params['selector'] = selector
        return self._request(
            path,
            data=None,
            params=params,
            headers=headers
        )

    @sp_endpoint('/amc/models/v1/mlInputChannels', method='POST', headers=['Amazon-Ads-AccountId'])
    def create_ml_input_channel(self, body: dict, amazon_marketing_cloud_instance_id: str, version: str = "1", selector=None, **kwargs) -> ApiResponse:
        r"""
        create_ml_input_channel(body: dict, amazon_marketing_cloud_instance_id: str, version: str = "1", selector=None) -> ApiResponse

        Create an ML input channel (operationId: CreateMlInputChannel)

        Query Parameters
            | **Amazon-Marketing-Cloud-InstanceId** (string) [required] AMC instance identifier

        Request Body (application/vnd.amcmodelbasedaudience.v{version}+json)
            | **configuredModelAlgorithmAssociations** (array[string]) [required] ARN(s) of configured model algorithm association(s)
            | **name** (string) [required] Name of the ML input channel
            | **queryParameters** (object) [required] AMC query definition
                | **amcQuery** (string) [required] Customer created query
                | **timeWindowStart** (string) [required] UTC date-time yyyy-MM-dd'T'HH:mm:ss'Z'
                | **timeWindowEnd** (string) [required] UTC date-time yyyy-MM-dd'T'HH:mm:ss'Z'
                | **inputParameters** (object) [optional]
                | **parameterValues** (object) [optional]
            | **enforceAggregationThresholds** (boolean) [optional] Default false
            | **enforceUserLevelTargeting** (boolean) [optional]
            | **idempotencyKey** (string) [optional] Prevent duplicate records
            | **outputFormat** (string) [optional] CSV or PARQUET, defaults to CSV

        Headers
            | **Amazon-Advertising-API-ClientId** (string) [required] Sent from credentials
            | **Amazon-Ads-AccountId** (string) [optional] From account_id

        Returns
            ApiResponse
                | **mlInputChannelId** (string)

        """
        media_type = f'application/vnd.amcmodelbasedaudience.v{version}+json'
        headers = {"Accept": media_type, "Content-Type": media_type}
        path = kwargs.pop('path')
        params = dict(kwargs)
        params['Amazon-Marketing-Cloud-InstanceId'] = amazon_marketing_cloud_instance_id
        if selector:
            params['selector'] = selector
        return self._request(
            path,
            data=Utils.convert_body(body, False),
            params=params,
            headers=headers
        )

    @sp_endpoint('/amc/models/v1/mlInputChannels/list', method='POST', headers=['Amazon-Ads-AccountId'])
    def list_ml_input_channels(self, amazon_marketing_cloud_instance_id: str, version: str = "1", max_results: int = 100, next_token: str = None, selector=None, **kwargs) -> ApiResponse:
        r"""
        list_ml_input_channels(amazon_marketing_cloud_instance_id: str, version: str = "1", max_results: int = 100, next_token: str = None, selector=None) -> ApiResponse

        List ML input channels (operationId: ListMlInputChannelByInstanceId)

        Query Parameters
            | **Amazon-Marketing-Cloud-InstanceId** (string) [required] AMC instance identifier
            | **maxResults** (integer) [optional] Min 1, max 100. Default 100
            | **nextToken** (string) [optional] Token to retrieve subsequent page

        Headers
            | **Amazon-Advertising-API-ClientId** (string) [required] Sent from credentials
            | **Amazon-Ads-AccountId** (string) [optional] From account_id

        Returns
            ApiResponse
                | **mlInputChannels** (array) List of input channel metadata

        """
        media_type = f'application/vnd.amcmodelbasedaudience.v{version}+json'
        headers = {"Accept": media_type, "Content-Type": media_type}
        path = kwargs.pop('path')
        params = dict(kwargs)
        params['Amazon-Marketing-Cloud-InstanceId'] = amazon_marketing_cloud_instance_id
        params['maxResults'] = max_results
        if next_token:
            params['nextToken'] = next_token
        if selector:
            params['selector'] = selector
        return self._request(
            path,
            data=None,
            params=params,
            headers=headers
        )

    @sp_endpoint('/amc/models/v1/mlInputChannels/{}', method='GET', headers=['Amazon-Ads-AccountId'])
    def get_ml_input_channel(self, ml_input_channel_id: str, amazon_marketing_cloud_instance_id: str, version: str = "1", selector=None, **kwargs) -> ApiResponse:
        r"""
        get_ml_input_channel(ml_input_channel_id: str, amazon_marketing_cloud_instance_id: str, version: str = "1", selector=None) -> ApiResponse

        Get ML input channel metadata (operationId: GetMlInputChannel)

        Path Parameters
            | **mlInputChannelId** (string) [required] ML input channel identifier

        Query Parameters
            | **Amazon-Marketing-Cloud-InstanceId** (string) [required] AMC instance identifier

        Headers
            | **Amazon-Advertising-API-ClientId** (string) [required] Sent from credentials
            | **Amazon-Ads-AccountId** (string) [optional] From account_id

        Returns
            ApiResponse
                | **mlInputChannel** (object) ML input channel metadata

        """
        media_type = f'application/vnd.amcmodelbasedaudience.v{version}+json'
        headers = {"Accept": media_type, "Content-Type": media_type}
        path = fill_query_params(kwargs.pop('path'), ml_input_channel_id)
        params = dict(kwargs)
        params['Amazon-Marketing-Cloud-InstanceId'] = amazon_marketing_cloud_instance_id
        if selector:
            params['selector'] = selector
        return self._request(
            path,
            data=None,
            params=params,
            headers=headers
        )

    @sp_endpoint('/amc/models/v1/mlInputChannels/{}', method='DELETE', headers=['Amazon-Ads-AccountId'])
    def delete_ml_input_channel(self, ml_input_channel_id: str, amazon_marketing_cloud_instance_id: str, version: str = "1", selector=None, **kwargs) -> ApiResponse:
        r"""
        delete_ml_input_channel(ml_input_channel_id: str, amazon_marketing_cloud_instance_id: str, version: str = "1", selector=None) -> ApiResponse

        Delete an ML input channel (operationId: DeleteMlInputChannel)

        Path Parameters
            | **mlInputChannelId** (string) [required] ML input channel identifier

        Query Parameters
            | **Amazon-Marketing-Cloud-InstanceId** (string) [required] AMC instance identifier

        Headers
            | **Amazon-Advertising-API-ClientId** (string) [required] Sent from credentials
            | **Amazon-Ads-AccountId** (string) [optional] From account_id

        Returns
            ApiResponse
                (204 No Content on success)

        """
        media_type = f'application/vnd.amcmodelbasedaudience.v{version}+json'
        headers = {"Accept": media_type, "Content-Type": media_type}
        path = fill_query_params(kwargs.pop('path'), ml_input_channel_id)
        params = dict(kwargs)
        params['Amazon-Marketing-Cloud-InstanceId'] = amazon_marketing_cloud_instance_id
        if selector:
            params['selector'] = selector
        return self._request(
            path,
            data=None,
            params=params,
            headers=headers
        )

    @sp_endpoint('/amc/models/v1/modeledDatasets', method='POST', headers=['Amazon-Ads-AccountId'])
    def create_modeled_dataset(self, body: dict, amazon_marketing_cloud_instance_id: str, version: str = "1", selector=None, **kwargs) -> ApiResponse:
        r"""
        create_modeled_dataset(body: dict, amazon_marketing_cloud_instance_id: str, version: str = "1", selector=None) -> ApiResponse

        Create a modeled dataset (operationId: CreateModeledDataset)

        Query Parameters
            | **Amazon-Marketing-Cloud-InstanceId** (string) [required] AMC instance identifier

        Request Body (application/vnd.amcmodelbasedaudience.v{version}+json)
            | **name** (string) [required] Name of the modeled dataset
            | **schema** (object) [required] Dataset schema
                | **tableColumns** (array) [required] List of columns (1-50)
                    | **columnName** (string) [required] Column name
                    | **dataType** (string) [required] Data type
                    | **userIdColumn** (boolean) [required] True for the ad user id column (must be STRING)
                    | **description** (string) [optional]
            | **description** (string) [optional] Description of the modeled dataset

        Headers
            | **Amazon-Advertising-API-ClientId** (string) [required] Sent from credentials
            | **Amazon-Ads-AccountId** (string) [optional] From account_id

        Returns
            ApiResponse
                | **modeledDatasetId** (string)

        """
        media_type = f'application/vnd.amcmodelbasedaudience.v{version}+json'
        headers = {"Accept": media_type, "Content-Type": media_type}
        path = kwargs.pop('path')
        params = dict(kwargs)
        params['Amazon-Marketing-Cloud-InstanceId'] = amazon_marketing_cloud_instance_id
        if selector:
            params['selector'] = selector
        return self._request(
            path,
            data=Utils.convert_body(body, False),
            params=params,
            headers=headers
        )

    @sp_endpoint('/amc/models/v1/modeledDatasets/list', method='POST', headers=['Amazon-Ads-AccountId'])
    def list_modeled_datasets(self, amazon_marketing_cloud_instance_id: str, version: str = "1", max_results: int = 100, next_token: str = None, selector=None, **kwargs) -> ApiResponse:
        r"""
        list_modeled_datasets(amazon_marketing_cloud_instance_id: str, version: str = "1", max_results: int = 100, next_token: str = None, selector=None) -> ApiResponse

        List modeled datasets (operationId: ListModeledDatasetByInstanceId)

        Query Parameters
            | **Amazon-Marketing-Cloud-InstanceId** (string) [required] AMC instance identifier
            | **maxResults** (integer) [optional] Min 1, max 100. Default 100
            | **nextToken** (string) [optional] Token to retrieve subsequent page

        Headers
            | **Amazon-Advertising-API-ClientId** (string) [required] Sent from credentials
            | **Amazon-Ads-AccountId** (string) [optional] From account_id

        Returns
            ApiResponse
                | **modeledDatasets** (array) List of modeled dataset metadata

        """
        media_type = f'application/vnd.amcmodelbasedaudience.v{version}+json'
        headers = {"Accept": media_type, "Content-Type": media_type}
        path = kwargs.pop('path')
        params = dict(kwargs)
        params['Amazon-Marketing-Cloud-InstanceId'] = amazon_marketing_cloud_instance_id
        params['maxResults'] = max_results
        if next_token:
            params['nextToken'] = next_token
        if selector:
            params['selector'] = selector
        return self._request(
            path,
            data=None,
            params=params,
            headers=headers
        )

    @sp_endpoint('/amc/models/v1/modeledDatasets/{}', method='GET', headers=['Amazon-Ads-AccountId'])
    def get_modeled_dataset(self, modeled_dataset_id: str, amazon_marketing_cloud_instance_id: str, version: str = "1", selector=None, **kwargs) -> ApiResponse:
        r"""
        get_modeled_dataset(modeled_dataset_id: str, amazon_marketing_cloud_instance_id: str, version: str = "1", selector=None) -> ApiResponse

        Get modeled dataset metadata (operationId: GetModeledDataset)

        Path Parameters
            | **modeledDatasetId** (string) [required] Modeled dataset identifier

        Query Parameters
            | **Amazon-Marketing-Cloud-InstanceId** (string) [required] AMC instance identifier

        Headers
            | **Amazon-Advertising-API-ClientId** (string) [required] Sent from credentials
            | **Amazon-Ads-AccountId** (string) [optional] From account_id

        Returns
            ApiResponse
                | **modeledDataset** (object) Modeled dataset metadata

        """
        media_type = f'application/vnd.amcmodelbasedaudience.v{version}+json'
        headers = {"Accept": media_type, "Content-Type": media_type}
        path = fill_query_params(kwargs.pop('path'), modeled_dataset_id)
        params = dict(kwargs)
        params['Amazon-Marketing-Cloud-InstanceId'] = amazon_marketing_cloud_instance_id
        if selector:
            params['selector'] = selector
        return self._request(
            path,
            data=None,
            params=params,
            headers=headers
        )

    @sp_endpoint('/amc/models/v1/modeledDatasets/{}', method='DELETE', headers=['Amazon-Ads-AccountId'])
    def delete_modeled_dataset(self, modeled_dataset_id: str, amazon_marketing_cloud_instance_id: str, version: str = "1", selector=None, **kwargs) -> ApiResponse:
        r"""
        delete_modeled_dataset(modeled_dataset_id: str, amazon_marketing_cloud_instance_id: str, version: str = "1", selector=None) -> ApiResponse

        Delete a modeled dataset (operationId: DeleteModeledDataset)

        Path Parameters
            | **modeledDatasetId** (string) [required] Modeled dataset identifier

        Query Parameters
            | **Amazon-Marketing-Cloud-InstanceId** (string) [required] AMC instance identifier

        Headers
            | **Amazon-Advertising-API-ClientId** (string) [required] Sent from credentials
            | **Amazon-Ads-AccountId** (string) [optional] From account_id

        Returns
            ApiResponse
                (204 No Content on success)

        """
        media_type = f'application/vnd.amcmodelbasedaudience.v{version}+json'
        headers = {"Accept": media_type, "Content-Type": media_type}
        path = fill_query_params(kwargs.pop('path'), modeled_dataset_id)
        params = dict(kwargs)
        params['Amazon-Marketing-Cloud-InstanceId'] = amazon_marketing_cloud_instance_id
        if selector:
            params['selector'] = selector
        return self._request(
            path,
            data=None,
            params=params,
            headers=headers
        )

    @sp_endpoint('/amc/models/v1/modeledDatasetUploadJobs', method='POST', headers=['Amazon-Ads-AccountId'])
    def create_modeled_dataset_upload_job(self, body: dict, amazon_marketing_cloud_instance_id: str, version: str = "1", selector=None, **kwargs) -> ApiResponse:
        r"""
        create_modeled_dataset_upload_job(body: dict, amazon_marketing_cloud_instance_id: str, version: str = "1", selector=None) -> ApiResponse

        Create a modeled dataset upload job (operationId: CreateModeledDatasetUploadJob)

        Query Parameters
            | **Amazon-Marketing-Cloud-InstanceId** (string) [required] AMC instance identifier

        Request Body (application/vnd.amcmodelbasedaudience.v{version}+json)
            | **modeledDatasetId** (string) [required] Modeled dataset identifier
            | **trainedModelIds** (array[string]) [optional] Trained model IDs (max 1)
            | **inferenceJobIds** (array[string]) [optional] Inference job IDs (max 1)
            | **updateStrategy** (string) [optional] ADDITIVE or FULL_REPLACE

        Headers
            | **Amazon-Advertising-API-ClientId** (string) [required] Sent from credentials
            | **Amazon-Ads-AccountId** (string) [optional] From account_id

        Returns
            ApiResponse
                | **modeledDatasetUploadJobId** (string)

        """
        media_type = f'application/vnd.amcmodelbasedaudience.v{version}+json'
        headers = {"Accept": media_type, "Content-Type": media_type}
        path = kwargs.pop('path')
        params = dict(kwargs)
        params['Amazon-Marketing-Cloud-InstanceId'] = amazon_marketing_cloud_instance_id
        if selector:
            params['selector'] = selector
        return self._request(
            path,
            data=Utils.convert_body(body, False),
            params=params,
            headers=headers
        )

    @sp_endpoint('/amc/models/v1/modeledDatasetUploadJobs/list', method='POST', headers=['Amazon-Ads-AccountId'])
    def list_modeled_dataset_upload_jobs(self, amazon_marketing_cloud_instance_id: str, version: str = "1", max_results: int = 100, next_token: str = None, selector=None, **kwargs) -> ApiResponse:
        r"""
        list_modeled_dataset_upload_jobs(amazon_marketing_cloud_instance_id: str, version: str = "1", max_results: int = 100, next_token: str = None, selector=None) -> ApiResponse

        List modeled dataset upload jobs (operationId: ListModeledDatasetUploadJobByInstanceId)

        Query Parameters
            | **Amazon-Marketing-Cloud-InstanceId** (string) [required] AMC instance identifier
            | **maxResults** (integer) [optional] Min 1, max 100. Default 100
            | **nextToken** (string) [optional] Token to retrieve subsequent page

        Headers
            | **Amazon-Advertising-API-ClientId** (string) [required] Sent from credentials
            | **Amazon-Ads-AccountId** (string) [optional] From account_id

        Returns
            ApiResponse
                | **modeledDatasetUploadJobs** (array) List of upload job metadata

        """
        media_type = f'application/vnd.amcmodelbasedaudience.v{version}+json'
        headers = {"Accept": media_type, "Content-Type": media_type}
        path = kwargs.pop('path')
        params = dict(kwargs)
        params['Amazon-Marketing-Cloud-InstanceId'] = amazon_marketing_cloud_instance_id
        params['maxResults'] = max_results
        if next_token:
            params['nextToken'] = next_token
        if selector:
            params['selector'] = selector
        return self._request(
            path,
            data=None,
            params=params,
            headers=headers
        )

    @sp_endpoint('/amc/models/v1/modeledDatasetUploadJobs/{}', method='GET', headers=['Amazon-Ads-AccountId'])
    def get_modeled_dataset_upload_job(self, modeled_dataset_upload_job_id: str, amazon_marketing_cloud_instance_id: str, version: str = "1", selector=None, **kwargs) -> ApiResponse:
        r"""
        get_modeled_dataset_upload_job(modeled_dataset_upload_job_id: str, amazon_marketing_cloud_instance_id: str, version: str = "1", selector=None) -> ApiResponse

        Get modeled dataset upload job metadata (operationId: GetModeledDatasetUploadJob)

        Path Parameters
            | **modeledDatasetUploadJobId** (string) [required] Upload job identifier

        Query Parameters
            | **Amazon-Marketing-Cloud-InstanceId** (string) [required] AMC instance identifier

        Headers
            | **Amazon-Advertising-API-ClientId** (string) [required] Sent from credentials
            | **Amazon-Ads-AccountId** (string) [optional] From account_id

        Returns
            ApiResponse
                | **modeledDatasetUploadJob** (object) Upload job metadata

        """
        media_type = f'application/vnd.amcmodelbasedaudience.v{version}+json'
        headers = {"Accept": media_type, "Content-Type": media_type}
        path = fill_query_params(kwargs.pop('path'), modeled_dataset_upload_job_id)
        params = dict(kwargs)
        params['Amazon-Marketing-Cloud-InstanceId'] = amazon_marketing_cloud_instance_id
        if selector:
            params['selector'] = selector
        return self._request(
            path,
            data=None,
            params=params,
            headers=headers
        )

    @sp_endpoint('/amc/models/v1/trainedModels', method='POST', headers=['Amazon-Ads-AccountId'])
    def create_trained_model(self, body: dict, amazon_marketing_cloud_instance_id: str, version: str = "1", selector=None, **kwargs) -> ApiResponse:
        r"""
        create_trained_model(body: dict, amazon_marketing_cloud_instance_id: str, version: str = "1", selector=None) -> ApiResponse

        Create a trained model (operationId: CreateTrainedModel)

        Query Parameters
            | **Amazon-Marketing-Cloud-InstanceId** (string) [required] AMC instance identifier

        Request Body (application/vnd.amcmodelbasedaudience.v{version}+json)
            | **configuredModelAlgorithmAssociationArn** (string) [required] ARN of configured model algorithm association
            | **name** (string) [required] Customer provided name for trained model
            | **queryParameters** (object) [required] AMC query definition
                | **amcQuery** (string) [required] Customer created query
                | **timeWindowStart** (string) [required] UTC date-time yyyy-MM-dd'T'HH:mm:ss'Z'
                | **timeWindowEnd** (string) [required] UTC date-time yyyy-MM-dd'T'HH:mm:ss'Z'
                | **inputParameters** (array) [optional] Query input parameters
                | **parameterValues** (object) [optional] Custom parameters
            | **mlInputChannels** (array) [required] List of input channels (1-20)
                | **channelName** (string) [required] Channel name
                | **mlInputChannelId** (string) [required] ML input channel ID
            | **description** (string) [optional] Customer provided description
            | **enforceAnonymizedResults** (boolean) [optional] Default false
            | **enforceUserLevelTargeting** (boolean) [optional]
            | **environment** (object) [optional] Environment variables for Docker container
            | **featureFields** (object) [optional] Features for importance computation
            | **hyperParameters** (object) [optional] Algorithm-specific parameters
            | **idempotencyKey** (string) [optional] Prevent duplicate records
            | **incrementalTrainingDataChannels** (array) [optional] Incremental training models (max 1)
                | **channelName** (string) [required]
                | **trainedModelId** (string) [required]
            | **resourceConfig** (object) [optional] Training resource configuration
                | **instanceCount** (integer) [optional] Default 1, max 10
                | **instanceType** (string) [optional]
                | **volumeSizeInGb** (integer) [optional] Max 8192
            | **stoppingCondition** (object) [optional] Training time limit
                | **maxRuntimeInSeconds** (integer) [optional] Default 86400, max 2419200

        Headers
            | **Amazon-Advertising-API-ClientId** (string) [required] Sent from credentials
            | **Amazon-Ads-AccountId** (string) [optional] From account_id

        Returns
            ApiResponse
                | **trainedModelId** (string)

        """
        media_type = f'application/vnd.amcmodelbasedaudience.v{version}+json'
        headers = {"Accept": media_type, "Content-Type": media_type}
        path = kwargs.pop('path')
        params = dict(kwargs)
        params['Amazon-Marketing-Cloud-InstanceId'] = amazon_marketing_cloud_instance_id
        if selector:
            params['selector'] = selector
        return self._request(
            path,
            data=Utils.convert_body(body, False),
            params=params,
            headers=headers
        )

    @sp_endpoint('/amc/models/v1/trainedModels/list', method='POST', headers=['Amazon-Ads-AccountId'])
    def list_trained_models(self, amazon_marketing_cloud_instance_id: str, version: str = "1", max_results: int = 100, next_token: str = None, selector=None, **kwargs) -> ApiResponse:
        r"""
        list_trained_models(amazon_marketing_cloud_instance_id: str, version: str = "1", max_results: int = 100, next_token: str = None, selector=None) -> ApiResponse

        List trained models (operationId: ListTrainedModelByInstanceId)

        Query Parameters
            | **Amazon-Marketing-Cloud-InstanceId** (string) [required] AMC instance identifier
            | **maxResults** (integer) [optional] Min 1, max 100. Default 100
            | **nextToken** (string) [optional] Token to retrieve subsequent page

        Headers
            | **Amazon-Advertising-API-ClientId** (string) [required] Sent from credentials
            | **Amazon-Ads-AccountId** (string) [optional] From account_id

        Returns
            ApiResponse
                | **trainedModels** (array) List of trained model metadata

        """
        media_type = f'application/vnd.amcmodelbasedaudience.v{version}+json'
        headers = {"Accept": media_type, "Content-Type": media_type}
        path = kwargs.pop('path')
        params = dict(kwargs)
        params['Amazon-Marketing-Cloud-InstanceId'] = amazon_marketing_cloud_instance_id
        params['maxResults'] = max_results
        if next_token:
            params['nextToken'] = next_token
        if selector:
            params['selector'] = selector
        return self._request(
            path,
            data=None,
            params=params,
            headers=headers
        )

    @sp_endpoint('/amc/models/v1/trainedModels/{}', method='GET', headers=['Amazon-Ads-AccountId'])
    def get_trained_model(self, trained_model_id: str, amazon_marketing_cloud_instance_id: str, version: str = "1", selector=None, **kwargs) -> ApiResponse:
        r"""
        get_trained_model(trained_model_id: str, amazon_marketing_cloud_instance_id: str, version: str = "1", selector=None) -> ApiResponse

        Get trained model metadata (operationId: GetTrainedModel)

        Path Parameters
            | **trainedModelId** (string) [required] Trained model identifier

        Query Parameters
            | **Amazon-Marketing-Cloud-InstanceId** (string) [required] AMC instance identifier

        Headers
            | **Amazon-Advertising-API-ClientId** (string) [required] Sent from credentials
            | **Amazon-Ads-AccountId** (string) [optional] From account_id

        Returns
            ApiResponse
                | **trainedModel** (object) Trained model metadata

        """
        media_type = f'application/vnd.amcmodelbasedaudience.v{version}+json'
        headers = {"Accept": media_type, "Content-Type": media_type}
        path = fill_query_params(kwargs.pop('path'), trained_model_id)
        params = dict(kwargs)
        params['Amazon-Marketing-Cloud-InstanceId'] = amazon_marketing_cloud_instance_id
        if selector:
            params['selector'] = selector
        return self._request(
            path,
            data=None,
            params=params,
            headers=headers
        )

    @sp_endpoint('/amc/models/v1/trainedModels/{}', method='DELETE', headers=['Amazon-Ads-AccountId'])
    def delete_trained_model(self, trained_model_id: str, amazon_marketing_cloud_instance_id: str, version: str = "1", selector=None, **kwargs) -> ApiResponse:
        r"""
        delete_trained_model(trained_model_id: str, amazon_marketing_cloud_instance_id: str, version: str = "1", selector=None) -> ApiResponse

        Delete a trained model (operationId: DeleteTrainedModel)

        Path Parameters
            | **trainedModelId** (string) [required] Trained model identifier

        Query Parameters
            | **Amazon-Marketing-Cloud-InstanceId** (string) [required] AMC instance identifier

        Headers
            | **Amazon-Advertising-API-ClientId** (string) [required] Sent from credentials
            | **Amazon-Ads-AccountId** (string) [optional] From account_id

        Returns
            ApiResponse
                (204 No Content on success)

        """
        media_type = f'application/vnd.amcmodelbasedaudience.v{version}+json'
        headers = {"Accept": media_type, "Content-Type": media_type}
        path = fill_query_params(kwargs.pop('path'), trained_model_id)
        params = dict(kwargs)
        params['Amazon-Marketing-Cloud-InstanceId'] = amazon_marketing_cloud_instance_id
        if selector:
            params['selector'] = selector
        return self._request(
            path,
            data=None,
            params=params,
            headers=headers
        )

    @sp_endpoint('/amc/models/v1/trainedModels/{}/cancel', method='POST', headers=['Amazon-Ads-AccountId'])
    def cancel_trained_model(self, trained_model_id: str, amazon_marketing_cloud_instance_id: str, version: str = "1", selector=None, **kwargs) -> ApiResponse:
        r"""
        cancel_trained_model(trained_model_id: str, amazon_marketing_cloud_instance_id: str, version: str = "1", selector=None) -> ApiResponse

        Cancel a trained model training job (operationId: CancelTrainedModel)

        Path Parameters
            | **trainedModelId** (string) [required] Trained model identifier

        Query Parameters
            | **Amazon-Marketing-Cloud-InstanceId** (string) [required] AMC instance identifier

        Headers
            | **Amazon-Advertising-API-ClientId** (string) [required] Sent from credentials
            | **Amazon-Ads-AccountId** (string) [optional] From account_id

        Returns
            ApiResponse
                | **trainedModelId** (string)

        """
        media_type = f'application/vnd.amcmodelbasedaudience.v{version}+json'
        headers = {"Accept": media_type, "Content-Type": media_type}
        path = fill_query_params(kwargs.pop('path'), trained_model_id)
        params = dict(kwargs)
        params['Amazon-Marketing-Cloud-InstanceId'] = amazon_marketing_cloud_instance_id
        if selector:
            params['selector'] = selector
        return self._request(
            path,
            data=None,
            params=params,
            headers=headers
        )

    @sp_endpoint('/amc/models/v1/trainedModelInferenceJobs', method='POST', headers=['Amazon-Ads-AccountId'])
    def create_trained_model_inference_job(self, body: dict, amazon_marketing_cloud_instance_id: str, version: str = "1", selector=None, **kwargs) -> ApiResponse:
        r"""
        create_trained_model_inference_job(body: dict, amazon_marketing_cloud_instance_id: str, version: str = "1", selector=None) -> ApiResponse

        Create a trained model inference job (operationId: CreateTrainedModelInferenceJob)

        Query Parameters
            | **Amazon-Marketing-Cloud-InstanceId** (string) [required] AMC instance identifier

        Request Body (application/vnd.amcmodelbasedaudience.v{version}+json)
            | **trainedModelId** (string) [required] Trained model identifier
            | **name** (string) [required] Name of the inference job
            | **mlInputChannelId** (string) [required] ML input channel identifier
            | **resourceConfig** (object) [required] Inference resource configuration
                | **instanceCount** (integer) [optional] Default 1, max 10
                | **instanceType** (string) [optional]
            | **enforceUserLevelTargeting** (boolean) [required]
            | **configuredModelAlgorithmAssociationArn** (string) [optional] ARN of configured model algorithm association
            | **description** (string) [optional] Description of the inference job
            | **enforceAnonymizedResults** (boolean) [optional] Default false
            | **environment** (object) [optional] Environment variables for Docker container
            | **idempotencyKey** (string) [optional] Prevent duplicate records
            | **containerExecutionParameters** (object) [optional] Container execution params
                | **maxPayloadInMb** (integer) [optional] Min 1, max 100

        Headers
            | **Amazon-Advertising-API-ClientId** (string) [required] Sent from credentials
            | **Amazon-Ads-AccountId** (string) [optional] From account_id

        Returns
            ApiResponse
                | **trainedModelInferenceJobId** (string)

        """
        media_type = f'application/vnd.amcmodelbasedaudience.v{version}+json'
        headers = {"Accept": media_type, "Content-Type": media_type}
        path = kwargs.pop('path')
        params = dict(kwargs)
        params['Amazon-Marketing-Cloud-InstanceId'] = amazon_marketing_cloud_instance_id
        if selector:
            params['selector'] = selector
        return self._request(
            path,
            data=Utils.convert_body(body, False),
            params=params,
            headers=headers
        )

    @sp_endpoint('/amc/models/v1/trainedModelInferenceJobs/list', method='POST', headers=['Amazon-Ads-AccountId'])
    def list_trained_model_inference_jobs(self, amazon_marketing_cloud_instance_id: str, version: str = "1", max_results: int = 100, next_token: str = None, selector=None, **kwargs) -> ApiResponse:
        r"""
        list_trained_model_inference_jobs(amazon_marketing_cloud_instance_id: str, version: str = "1", max_results: int = 100, next_token: str = None, selector=None) -> ApiResponse

        List trained model inference jobs (operationId: ListTrainedModelInferenceJobByInstanceId)

        Query Parameters
            | **Amazon-Marketing-Cloud-InstanceId** (string) [required] AMC instance identifier
            | **maxResults** (integer) [optional] Min 1, max 100. Default 100
            | **nextToken** (string) [optional] Token to retrieve subsequent page

        Headers
            | **Amazon-Advertising-API-ClientId** (string) [required] Sent from credentials
            | **Amazon-Ads-AccountId** (string) [optional] From account_id

        Returns
            ApiResponse
                | **trainedModelInferenceJobs** (array) List of inference job metadata

        """
        media_type = f'application/vnd.amcmodelbasedaudience.v{version}+json'
        headers = {"Accept": media_type, "Content-Type": media_type}
        path = kwargs.pop('path')
        params = dict(kwargs)
        params['Amazon-Marketing-Cloud-InstanceId'] = amazon_marketing_cloud_instance_id
        params['maxResults'] = max_results
        if next_token:
            params['nextToken'] = next_token
        if selector:
            params['selector'] = selector
        return self._request(
            path,
            data=None,
            params=params,
            headers=headers
        )

    @sp_endpoint('/amc/models/v1/trainedModelInferenceJobs/{}', method='GET', headers=['Amazon-Ads-AccountId'])
    def get_trained_model_inference_job(self, trained_model_inference_job_id: str, amazon_marketing_cloud_instance_id: str, version: str = "1", selector=None, **kwargs) -> ApiResponse:
        r"""
        get_trained_model_inference_job(trained_model_inference_job_id: str, amazon_marketing_cloud_instance_id: str, version: str = "1", selector=None) -> ApiResponse

        Get trained model inference job metadata (operationId: GetTrainedModelInferenceJob)

        Path Parameters
            | **trainedModelInferenceJobId** (string) [required] Inference job identifier

        Query Parameters
            | **Amazon-Marketing-Cloud-InstanceId** (string) [required] AMC instance identifier

        Headers
            | **Amazon-Advertising-API-ClientId** (string) [required] Sent from credentials
            | **Amazon-Ads-AccountId** (string) [optional] From account_id

        Returns
            ApiResponse
                | **trainedModelInferenceJob** (object) Inference job metadata

        """
        media_type = f'application/vnd.amcmodelbasedaudience.v{version}+json'
        headers = {"Accept": media_type, "Content-Type": media_type}
        path = fill_query_params(kwargs.pop('path'), trained_model_inference_job_id)
        params = dict(kwargs)
        params['Amazon-Marketing-Cloud-InstanceId'] = amazon_marketing_cloud_instance_id
        if selector:
            params['selector'] = selector
        return self._request(
            path,
            data=None,
            params=params,
            headers=headers
        )

    @sp_endpoint('/amc/models/v1/trainedModelInferenceJobs/{}/cancel', method='POST', headers=['Amazon-Ads-AccountId'])
    def cancel_trained_model_inference_job(self, trained_model_inference_job_id: str, amazon_marketing_cloud_instance_id: str, version: str = "1", selector=None, **kwargs) -> ApiResponse:
        r"""
        cancel_trained_model_inference_job(trained_model_inference_job_id: str, amazon_marketing_cloud_instance_id: str, version: str = "1", selector=None) -> ApiResponse

        Cancel a trained model inference job (operationId: CancelTrainedModelInferenceJob)

        Path Parameters
            | **trainedModelInferenceJobId** (string) [required] Inference job identifier

        Query Parameters
            | **Amazon-Marketing-Cloud-InstanceId** (string) [required] AMC instance identifier

        Headers
            | **Amazon-Advertising-API-ClientId** (string) [required] Sent from credentials
            | **Amazon-Ads-AccountId** (string) [optional] From account_id

        Returns
            ApiResponse
                | **trainedModelInferenceJobId** (string)

        """
        media_type = f'application/vnd.amcmodelbasedaudience.v{version}+json'
        headers = {"Accept": media_type, "Content-Type": media_type}
        path = fill_query_params(kwargs.pop('path'), trained_model_inference_job_id)
        params = dict(kwargs)
        params['Amazon-Marketing-Cloud-InstanceId'] = amazon_marketing_cloud_instance_id
        if selector:
            params['selector'] = selector
        return self._request(
            path,
            data=None,
            params=params,
            headers=headers
        )
   