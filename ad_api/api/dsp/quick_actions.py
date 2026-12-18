"""Quick actions /dsp/v1/quickactions.

Contract: DSP Quick Actions 3.0, the *Quick actions* entry at the end of the DSP
tree. Five operations: create executions in bulk, read them in bulk, execute one
action, read one execution, and start an execution.

**Three required headers here, and two of them are unique in this package:**

- ``Amazon-Advertising-API-AdvertiserId``
- ``Amazon-Advertising-API-MarketplaceId``

Neither appears in any other DSP family, so they are **not** in the identity
header set ``sp_endpoint`` knows: they travel as plain headers that the method
sets itself, taken from the call. ``ClientId`` is required too;
``Amazon-Ads-AccountId`` is optional.

**The media types pair up by request, and the version is ``1.0``:**

- ``vnd.dspbatchcreateexecutionsrequest.v1.0`` -> ``...response.v1``
- ``vnd.dspbatchgetexecutionsrequest.v1.0`` -> ``...response.v1``
- ``vnd.dspexecution.v1`` on the three single-execution routes

Note the asymmetry: the **request** carries ``v1.0`` and the **answer** carries
``v1``. Both come from the same ``version`` argument, and the ``.0`` is dropped
on the answer side.

Success codes: **207** on the two batch routes, **201** on the execute, ``200``
on the read and the start.
"""

from ad_api.base import Client, sp_endpoint, fill_query_params, ApiResponse, Utils


def _identity_headers(kwargs):
    """The advertiser and marketplace headers, which no other DSP route takes."""
    advertiser = kwargs.pop("advertiserId", None)
    marketplace = kwargs.pop("marketplaceId", None)
    if not advertiser or not marketplace:
        raise ValueError(
            "advertiserId and marketplaceId are required: the contract makes "
            "Amazon-Advertising-API-AdvertiserId and "
            "Amazon-Advertising-API-MarketplaceId mandatory on every route "
            "of this family.")
    return {"Amazon-Advertising-API-AdvertiserId": advertiser,
            "Amazon-Advertising-API-MarketplaceId": marketplace}


class DspQuickActions(Client):
    r"""Quick actions - /dsp/v1/quickactions

    Documentation: https://advertising.amazon.com/API/docs/en-us/dsp-quick-actions

    Executes predefined quick actions (bulk operations) for DSP campaigns.
    **Unique headers**: ``Amazon-Advertising-API-AdvertiserId`` and
    ``Amazon-Advertising-API-MarketplaceId`` required on every call (passed as
    ``advertiserId``, ``marketplaceId`` params). ``AccountId`` optional.
    Version ``1.0``: requests carry ``v1.0``, responses ``v1`` (dropped ``.0``).
    Batch routes: **207** multi-status. Execute: **201**. Read/Start: **200**.
    ``selector`` chooses ``profile_id`` | ``account_id``.
    """

    @sp_endpoint('/dsp/v1/quickactions/batchCreateExecutions', method='POST',
                 headers=['Amazon-Ads-AccountId'])
    def batch_create_executions(self, advertiserId, marketplaceId, version: str = "1.0", **kwargs) -> ApiResponse:
        r"""
        Creates executions in bulk.

        **advertiserId** (str): The advertiser ID (goes in ``Amazon-Advertising-API-AdvertiserId``, required)

        **marketplaceId** (str): The marketplace ID (goes in ``Amazon-Advertising-API-MarketplaceId``, required)

        **version** (str): Version in the media type, ``1.0`` [optional]

        **selector** (str): ``profile_id`` or ``account_id`` [optional]

        Request Body [Required]
            Media type: ``application/vnd.dspbatchcreateexecutionsrequest.v{version}+json``

            .. list-table::
               :header-rows: 1
               :widths: 25 20 10 45

               * - Field
                 - Type
                 - Required
                 - Description
               * - **executions**
                 - list[object]
                 - **Yes**
                 - Array of execution objects to create.
               * - **executions[].actionId**
                 - str
                 - **Yes**
                 - Action identifier.
               * - **executions[].parameters**
                 - object
                 - **Yes**
                 - Action-specific parameters.
               * - **executions[].preview**
                 - bool
                 - **Yes**
                 - Run in preview mode (no changes applied).

        Headers

        - **Amazon-Advertising-API-AdvertiserId** (str, required): Advertiser identifier.
        - **Amazon-Advertising-API-MarketplaceId** (str, required): Marketplace identifier.
        - **Amazon-Ads-AccountId** (str, optional): Account identifier.
        - **Content-Type**: application/vnd.dspbatchcreateexecutionsrequest.v{version}+json (set automatically)
        - **Accept**: application/vnd.dspbatchcreateexecutionsresponse.v{major}+json (set automatically)

        Returns

        ApiResponse: **207** multi-status, one per execution.

        .. list-table::
           :header-rows: 1
           :widths: 25 20 55

           * - Field
             - Type
             - Description
           * - **executions**
             - list
             - Array of execution results.
           * - **executions[].executionId**
             - str
             - Execution identifier.
           * - **executions[].actionId**
             - str
             - Action identifier.
           * - **executions[].status**
             - str
             - Execution status.
           * - **executions[].errors**
             - list
             - Error objects if failed.
           * - **executions[].createdAt**
             - str
             - ISO timestamp of creation.
           * - **requestId**
             - str
             - Request identifier.

        Error responses: ``400``, ``401``, ``403``, ``429``, ``500`` as application/json Error object.
        """
        media_type = 'application/vnd.dspbatchcreateexecutionsrequest.v' + version + '+json'
        accept = 'application/vnd.dspbatchcreateexecutionsresponse.v' + version.split('.')[0] + '+json'
        headers = {"Accept": accept, "Content-Type": media_type}
        headers.update(_identity_headers({"advertiserId": advertiserId, "marketplaceId": marketplaceId}))
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/v1/quickactions/batchGetExecutions', method='POST',
                 headers=['Amazon-Ads-AccountId'])
    def batch_get_executions(self, advertiserId, marketplaceId, version: str = "1.0", **kwargs) -> ApiResponse:
        r"""
        Reads executions in bulk.

        **advertiserId** (str): The advertiser ID (goes in ``Amazon-Advertising-API-AdvertiserId``, required)

        **marketplaceId** (str): The marketplace ID (goes in ``Amazon-Advertising-API-MarketplaceId``, required)

        **version** (str): Version in the media type, ``1.0`` [optional]

        **selector** (str): ``profile_id`` or ``account_id`` [optional]

        Request Body [Required]
            Media type: ``application/vnd.dspbatchgetexecutionsrequest.v{version}+json``

            .. list-table::
               :header-rows: 1
               :widths: 25 20 10 45

               * - Field
                 - Type
                 - Required
                 - Description
               * - **executionIds**
                 - list[str]
                 - **Yes**
                 - Array of execution IDs to retrieve.

        Headers

        - **Amazon-Advertising-API-AdvertiserId** (str, required): Advertiser identifier.
        - **Amazon-Advertising-API-MarketplaceId** (str, required): Marketplace identifier.
        - **Amazon-Ads-AccountId** (str, optional): Account identifier.
        - **Content-Type**: application/vnd.dspbatchgetexecutionsrequest.v{version}+json (set automatically)
        - **Accept**: application/vnd.dspbatchgetexecutionsresponse.v{major}+json (set automatically)

        Returns

        ApiResponse: **207** multi-status.

        .. list-table::
           :header-rows: 1
           :widths: 25 20 55

           * - Field
             - Type
             - Description
           * - **executions**
             - list
             - Array of execution objects.
           * - **executions[].executionId**
             - str
             - Execution identifier.
           * - **executions[].actionId**
             - str
             - Action identifier.
           * - **executions[].status**
             - str
             - Execution status.
           * - **executions[].parameters**
             - object
             - Action-specific parameters.
           * - **executions[].result**
             - object
             - Execution result object.
           * - **executions[].createdAt**
             - str
             - ISO timestamp of creation.
           * - **executions[].startedAt**
             - str
             - ISO timestamp of start.
           * - **executions[].completedAt**
             - str
             - ISO timestamp of completion.
           * - **requestId**
             - str
             - Request identifier.

        Error responses: ``400``, ``401``, ``403``, ``429``, ``500`` as application/json Error object.
        """
        media_type = 'application/vnd.dspbatchgetexecutionsrequest.v' + version + '+json'
        accept = 'application/vnd.dspbatchgetexecutionsresponse.v' + version.split('.')[0] + '+json'
        headers = {"Accept": accept, "Content-Type": media_type}
        headers.update(_identity_headers({"advertiserId": advertiserId, "marketplaceId": marketplaceId}))
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/v1/quickactions/{}/executions', method='POST',
                 headers=['Amazon-Ads-AccountId'])
    def create_execution(self, actionId, advertiserId, marketplaceId, version: str = "1.0", **kwargs) -> ApiResponse:
        r"""
        Executes one quick action.

        **actionId** (str): The action identifier (path parameter, required)

        **advertiserId** (str): The advertiser ID (goes in ``Amazon-Advertising-API-AdvertiserId``, required)

        **marketplaceId** (str): The marketplace ID (goes in ``Amazon-Advertising-API-MarketplaceId``, required)

        **version** (str): Version in the media type, ``1.0`` [optional]

        **selector** (str): ``profile_id`` or ``account_id`` [optional]

        **preview** (str): ``preview`` query, run without applying [optional]

        Request Body [Optional]
            Media type: ``application/vnd.dspexecution.v{major}+json``

            .. list-table::
               :header-rows: 1
               :widths: 25 20 10 45

               * - Field
                 - Type
                 - Required
                 - Description
               * - **parameters**
                 - object
                 - No
                 - Action-specific parameters.
               * - **preview**
                 - bool
                 - No
                 - Run in preview mode (no changes applied).

        Headers

        - **Amazon-Advertising-API-AdvertiserId** (str, required): Advertiser identifier.
        - **Amazon-Advertising-API-MarketplaceId** (str, required): Marketplace identifier.
        - **Amazon-Ads-AccountId** (str, optional): Account identifier.
        - **Content-Type**: application/vnd.dspexecution.v{major}+json (set automatically)
        - **Accept**: application/vnd.dspexecution.v{major}+json (set automatically)

        Returns

        ApiResponse: **201 created**, with the execution.

        .. list-table::
           :header-rows: 1
           :widths: 25 20 55

           * - Field
             - Type
             - Description
           * - **executionId**
             - str
             - Execution identifier.
           * - **actionId**
             - str
             - Action identifier.
           * - **status**
             - str
             - Execution status.
           * - **parameters**
             - object
             - Action-specific parameters.
           * - **preview**
             - bool
             - Preview mode flag.
           * - **createdAt**
             - str
             - ISO timestamp of creation.

        Error responses: ``400``, ``401``, ``403``, ``429``, ``500`` as application/json Error object.
        """
        media_type = 'application/vnd.dspexecution.v' + version.split('.')[0] + '+json'
        headers = {"Accept": media_type, "Content-Type": media_type}
        headers.update(_identity_headers({"advertiserId": advertiserId, "marketplaceId": marketplaceId}))
        return self._request(fill_query_params(kwargs.pop('path'), actionId),
                             params=kwargs, headers=headers)

    @sp_endpoint('/dsp/v1/quickactions/{}/executions/{}', method='GET',
                 headers=['Amazon-Ads-AccountId'])
    def get_execution(self, actionId, executionId, advertiserId, marketplaceId, version: str = "1.0", **kwargs) -> ApiResponse:
        r"""
        Reads one execution.

        **actionId** (str): The action identifier (path parameter, required)

        **executionId** (str): The execution identifier (path parameter, required)

        **advertiserId** (str): The advertiser ID (goes in ``Amazon-Advertising-API-AdvertiserId``, required)

        **marketplaceId** (str): The marketplace ID (goes in ``Amazon-Advertising-API-MarketplaceId``, required)

        **version** (str): Version in the media type, ``1.0`` [optional]

        **selector** (str): ``profile_id`` or ``account_id`` [optional]

        Headers

        - **Amazon-Advertising-API-AdvertiserId** (str, required): Advertiser identifier.
        - **Amazon-Advertising-API-MarketplaceId** (str, required): Marketplace identifier.
        - **Amazon-Ads-AccountId** (str, optional): Account identifier.
        - **Accept**: application/vnd.dspexecution.v{major}+json (set automatically)

        Returns

        ApiResponse: ``200``, with the execution.

        .. list-table::
           :header-rows: 1
           :widths: 25 20 55

           * - Field
             - Type
             - Description
           * - **executionId**
             - str
             - Execution identifier.
           * - **actionId**
             - str
             - Action identifier.
           * - **status**
             - str
             - Execution status.
           * - **parameters**
             - object
             - Action-specific parameters.
           * - **result**
             - object
             - Execution result object.
           * - **preview**
             - bool
             - Preview mode flag.
           * - **createdAt**
             - str
             - ISO timestamp of creation.
           * - **startedAt**
             - str
             - ISO timestamp of start.
           * - **completedAt**
             - str
             - ISO timestamp of completion.
           * - **error**
             - object
             - Error object if failed.

        Error responses: ``400``, ``401``, ``403``, ``429``, ``500`` as application/json Error object.
        """
        media_type = 'application/vnd.dspexecution.v' + version.split('.')[0] + '+json'
        headers = {"Accept": media_type}
        headers.update(_identity_headers({"advertiserId": advertiserId, "marketplaceId": marketplaceId}))
        return self._request(fill_query_params(kwargs.pop('path'), actionId, executionId),
                             params=kwargs, headers=headers)

    @sp_endpoint('/dsp/v1/quickactions/{}/executions/{}/start', method='PUT',
                 headers=['Amazon-Ads-AccountId'])
    def start_execution(self, actionId, executionId, advertiserId, marketplaceId, version: str = "1.0", **kwargs) -> ApiResponse:
        r"""
        Starts an execution that was created in preview mode.

        **actionId** (str): The action identifier (path parameter, required)

        **executionId** (str): The execution identifier (path parameter, required)

        **advertiserId** (str): The advertiser ID (goes in ``Amazon-Advertising-API-AdvertiserId``, required)

        **marketplaceId** (str): The marketplace ID (goes in ``Amazon-Advertising-API-MarketplaceId``, required)

        **version** (str): Version in the media type, ``1.0`` [optional]

        **selector** (str): ``profile_id`` or ``account_id`` [optional]

        **omitStepIds** (list[str]): Step IDs to skip during execution [optional]

        Request Body [Optional]
            Media type: ``application/vnd.dspexecution.v{major}+json``

            .. list-table::
               :header-rows: 1
               :widths: 25 20 10 45

               * - Field
                 - Type
                 - Required
                 - Description
               * - **omitStepIds**
                 - list[str]
                 - No
                 - Step IDs to skip during execution.

        Headers

        - **Amazon-Advertising-API-AdvertiserId** (str, required): Advertiser identifier.
        - **Amazon-Advertising-API-MarketplaceId** (str, required): Marketplace identifier.
        - **Amazon-Ads-AccountId** (str, optional): Account identifier.
        - **Accept**: application/vnd.dspexecution.v{major}+json (set automatically)

        Returns

        ApiResponse: ``200``, with the execution.

        .. list-table::
           :header-rows: 1
           :widths: 25 20 55

           * - Field
             - Type
             - Description
           * - **executionId**
             - str
             - Execution identifier.
           * - **actionId**
             - str
             - Action identifier.
           * - **status**
             - str
             - Execution status.
           * - **parameters**
             - object
             - Action-specific parameters.
           * - **result**
             - object
             - Execution result object.
           * - **createdAt**
             - str
             - ISO timestamp of creation.
           * - **startedAt**
             - str
             - ISO timestamp of start.
           * - **completedAt**
             - str
             - ISO timestamp of completion.

        Error responses: ``400``, ``401``, ``403``, ``429``, ``500`` as application/json Error object.
        """
        media_type = 'application/vnd.dspexecution.v' + version.split('.')[0] + '+json'
        headers = {"Accept": media_type}
        headers.update(_identity_headers({"advertiserId": advertiserId, "marketplaceId": marketplaceId}))
        return self._request(fill_query_params(kwargs.pop('path'), actionId, executionId),
                             params=kwargs, headers=headers)