from ad_api.base import Client, sp_endpoint, ApiResponse, Utils

class StreamSubscriptions(Client):
    r"""
    StreamSubscriptions(account='default', marketplace: Marketplaces = Marketplaces.EU, credentials=None, debug=False)

    Amazon Ads API v1 - unified StreamSubscriptions endpoints

    The v1 API is not split by product: calls go to the same
    ``/adsApi/v1/...`` resource family. See each method for the
    request body, headers and permissions its contract declares.

    The contract declares only Amazon-Ads-ClientId; marked
    Scope+AccountId following CommitmentSpends, where a
    profile id was required in practice.
    """

    # Contract declares only Amazon-Ads-ClientId; marked
    # Scope+AccountId following CommitmentSpends, where a
    # profile id was required in practice.
    @sp_endpoint('/adsApi/v1/create/streamSubscriptions', method='POST', headers=['Amazon-Ads-AccountId', 'Amazon-Advertising-API-Scope'])
    def create_stream_subscriptions(self, **kwargs) -> ApiResponse:
        r"""
        create_stream_subscriptions(body: dict) -> ApiResponse

        Amazon Ads API v1 - Create StreamSubscriptions (operationId: AdsApiv1CreateStreamSubscription)

        Create a new subscription Note: trailing slash in request uri is not allowed

        Request Body [Required]
            | **accessRequestedAccounts** (list<StreamSubscriptionCreateAccessRequestedAccountItem>) : [required] 1..2000 items
                | oneOf **advertiserAccountId** (string) : [required]
            | **streamSubscriptions** (list<StreamSubscriptionCreate>) : [required] 1..1 items
                | **configuration** (CreateStreamSubscriptionConfiguration) : [required]
                    | oneOf **dataset** (CreateStreamSubscriptionDatasetConfiguration) : [required] A subscription configuration that specifies the versioned dataset to subscribe to.
                        | **datasetId** (string) : [required] The stream dataset this subscription delivers data for.
                | **destination** (CreateStreamSubscriptionDestination) : [required]
                    | oneOf **s3Destination** (CreateS3Destination) : [required] A destination that delivers stream data to an Amazon S3 bucket, along with an SQS notification destination.
                        | **bucketArn** (string) : [required] The ARN of the Amazon S3 bucket that stream data is delivered to.
                        | **notification** (CreateSqsDestination) : [required]
                            | **queueArn** (string) : [required]

        Returns
            ApiResponse (207)

            | **error** (list<ErrorsIndex>) : [optional] 0..1 items
                | **errors** (list<Error>) : [required] 1..20 items
                    | **code** (ErrorCode) : [required] Enum [ BAD_REQUEST, CONFLICT, FORBIDDEN, INTERNAL_ERROR, NOT_FOUND, TOO_MANY_REQUESTS, UNAUTHORIZED ]
                    | **fieldLocation** (string) : [optional]
                    | **message** (string) : [required]
                | **index** (int) : [required] range 0..0 int32
            | **success** (list<StreamSubscriptionMultiStatusSuccess>) : [optional] 0..1 items
                | **index** (int) : [required] range 0..0 int32
                | **streamSubscription** (StreamSubscription) : [required]
                    | **configuration** (StreamSubscriptionConfiguration) : [required]
                        | oneOf **dataset** (StreamSubscriptionDatasetConfiguration) : [required] A subscription configuration that specifies the versioned dataset to subscribe to.
                            | **datasetId** (string) : [required] The stream dataset this subscription delivers data for.
                    | **creationDateTime** (string) : [required] ISO8601 Timestamp. date-time
                    | **destination** (StreamSubscriptionDestination) : [required]
                        | oneOf **s3Destination** (S3Destination) : [required] A destination that delivers stream data to an Amazon S3 bucket, along with an SQS notification destination.
                            | **bucketArn** (string) : [required] The ARN of the Amazon S3 bucket that stream data is delivered to.
                            | **notification** (SqsDestination) : [required]
                                | **queueArn** (string) : [required]
                    | **lastUpdatedDateTime** (string) : [required] ISO8601 Timestamp. date-time
                    | **status** (SubscriptionStatus) : [required] The lifecycle status of a stream subscription. Enum [ ACTIVE, ARCHIVED, SUSPENDED ]
                    | **streamSubscriptionId** (string) : [required]

            207 MultiStatus: inspect ``error`` and ``success`` in the payload
            to know which items succeeded and which failed.

        Headers
            | **Amazon-Ads-ClientId** (string) : [required] The identifier of a client associated with a 'Login with Amazon' account.

        Requires one of these permissions:
            ManagerAccount_Dev, advertiser_campaign_edit, nemo_report_view, MasterAccount_Viewer, MA_ReadOnly, advertiser_campaign_view, reports_edit, view_performance_dashboard, MasterAccount_Manager, nemo_report_edit
        """
        schema_version = 'application/json'
        headers = {"Accept": schema_version, "Content-Type": schema_version}
        account_id = kwargs.pop('account_id', None)
        if account_id:
            headers["Amazon-Ads-AccountId"] = account_id
        return self._request(kwargs.pop('path'), data=Utils.convert_body(kwargs.pop('body'), False), params=kwargs, headers=headers)

    # Contract declares only Amazon-Ads-ClientId; marked
    # Scope+AccountId following CommitmentSpends, where a
    # profile id was required in practice.
    @sp_endpoint('/adsApi/v1/delete/streamSubscriptions', method='POST', headers=['Amazon-Ads-AccountId', 'Amazon-Advertising-API-Scope'])
    def delete_stream_subscriptions(self, **kwargs) -> ApiResponse:
        r"""
        delete_stream_subscriptions(body: dict) -> ApiResponse

        Amazon Ads API v1 - Delete StreamSubscriptions (operationId: AdsApiv1DeleteStreamSubscription)

        Archive an existing subscription Note: trailing slash in request uri is not allowed

        Request Body [Required]
            | **accessRequestedAccounts** (list<StreamSubscriptionDeleteAccessRequestedAccountItem>) : [required] 1..2000 items
                | oneOf **advertiserAccountId** (string) : [required]
            | **streamSubscriptionIds** (list<string>) : [required] 1..1 items

        Returns
            ApiResponse (207)

            | **error** (list<ErrorsIndex>) : [optional] 0..1 items
                | **errors** (list<Error>) : [required] 1..20 items
                    | **code** (ErrorCode) : [required] Enum [ BAD_REQUEST, CONFLICT, FORBIDDEN, INTERNAL_ERROR, NOT_FOUND, TOO_MANY_REQUESTS, UNAUTHORIZED ]
                    | **fieldLocation** (string) : [optional]
                    | **message** (string) : [required]
                | **index** (int) : [required] range 0..0 int32
            | **success** (list<StreamSubscriptionMultiStatusSuccess>) : [optional] 0..1 items
                | **index** (int) : [required] range 0..0 int32
                | **streamSubscription** (StreamSubscription) : [required]
                    | **configuration** (StreamSubscriptionConfiguration) : [required]
                        | oneOf **dataset** (StreamSubscriptionDatasetConfiguration) : [required] A subscription configuration that specifies the versioned dataset to subscribe to.
                            | **datasetId** (string) : [required] The stream dataset this subscription delivers data for.
                    | **creationDateTime** (string) : [required] ISO8601 Timestamp. date-time
                    | **destination** (StreamSubscriptionDestination) : [required]
                        | oneOf **s3Destination** (S3Destination) : [required] A destination that delivers stream data to an Amazon S3 bucket, along with an SQS notification destination.
                            | **bucketArn** (string) : [required] The ARN of the Amazon S3 bucket that stream data is delivered to.
                            | **notification** (SqsDestination) : [required]
                                | **queueArn** (string) : [required]
                    | **lastUpdatedDateTime** (string) : [required] ISO8601 Timestamp. date-time
                    | **status** (SubscriptionStatus) : [required] The lifecycle status of a stream subscription. Enum [ ACTIVE, ARCHIVED, SUSPENDED ]
                    | **streamSubscriptionId** (string) : [required]

            207 MultiStatus: inspect ``error`` and ``success`` in the payload
            to know which items succeeded and which failed.

        Headers
            | **Amazon-Ads-ClientId** (string) : [required] The identifier of a client associated with a 'Login with Amazon' account.

        Requires one of these permissions:
            ManagerAccount_Dev, advertiser_campaign_edit, nemo_report_view, MasterAccount_Viewer, MA_ReadOnly, advertiser_campaign_view, reports_edit, view_performance_dashboard, MasterAccount_Manager, nemo_report_edit
        """
        schema_version = 'application/json'
        headers = {"Accept": schema_version, "Content-Type": schema_version}
        account_id = kwargs.pop('account_id', None)
        if account_id:
            headers["Amazon-Ads-AccountId"] = account_id
        return self._request(kwargs.pop('path'), data=Utils.convert_body(kwargs.pop('body'), False), params=kwargs, headers=headers)

    # Contract declares only Amazon-Ads-ClientId; marked
    # Scope+AccountId following CommitmentSpends, where a
    # profile id was required in practice.
    @sp_endpoint('/adsApi/v1/query/streamSubscriptions', method='POST', headers=['Amazon-Ads-AccountId', 'Amazon-Advertising-API-Scope'])
    def query_stream_subscriptions(self, **kwargs) -> ApiResponse:
        r"""
        query_stream_subscriptions(body: dict) -> ApiResponse

        Amazon Ads API v1 - Query StreamSubscriptions (operationId: AdsApiv1QueryStreamSubscription)

        Query subscriptions Note: trailing slash in request uri is not allowed

        Request Body [Required]
            | **accessRequestedAccounts** (list<QueryStreamSubscriptionRequestAccessRequestedAccountItem>) : [required] 1..2000 items
                | oneOf **advertiserAccountId** (string) : [required]
            | **maxResults** (int) : [optional] default 1000 range 1..5000 int32
            | **nextToken** (string) : [optional]

        Returns
            ApiResponse (200)

            | **nextToken** (string) : [optional]
            | **streamSubscriptions** (list<StreamSubscription>) : [optional] 0..5000 items
                | **configuration** (StreamSubscriptionConfiguration) : [required]
                    | oneOf **dataset** (StreamSubscriptionDatasetConfiguration) : [required] A subscription configuration that specifies the versioned dataset to subscribe to.
                        | **datasetId** (string) : [required] The stream dataset this subscription delivers data for.
                | **creationDateTime** (string) : [required] ISO8601 Timestamp. date-time
                | **destination** (StreamSubscriptionDestination) : [required]
                    | oneOf **s3Destination** (S3Destination) : [required] A destination that delivers stream data to an Amazon S3 bucket, along with an SQS notification destination.
                        | **bucketArn** (string) : [required] The ARN of the Amazon S3 bucket that stream data is delivered to.
                        | **notification** (SqsDestination) : [required]
                            | **queueArn** (string) : [required]
                | **lastUpdatedDateTime** (string) : [required] ISO8601 Timestamp. date-time
                | **status** (SubscriptionStatus) : [required] The lifecycle status of a stream subscription. Enum [ ACTIVE, ARCHIVED, SUSPENDED ]
                | **streamSubscriptionId** (string) : [required]

        Headers
            | **Amazon-Ads-ClientId** (string) : [required] The identifier of a client associated with a 'Login with Amazon' account.

        Requires one of these permissions:
            ManagerAccount_Dev, advertiser_campaign_edit, nemo_report_view, MasterAccount_Viewer, MA_ReadOnly, advertiser_campaign_view, reports_edit, view_performance_dashboard, MasterAccount_Manager, nemo_report_edit
        """
        schema_version = 'application/json'
        headers = {"Accept": schema_version, "Content-Type": schema_version}
        account_id = kwargs.pop('account_id', None)
        if account_id:
            headers["Amazon-Ads-AccountId"] = account_id
        return self._request(kwargs.pop('path'), data=Utils.convert_body(kwargs.pop('body'), False), params=kwargs, headers=headers)

    # Contract declares only Amazon-Ads-ClientId; marked
    # Scope+AccountId following CommitmentSpends, where a
    # profile id was required in practice.
    @sp_endpoint('/adsApi/v1/retrieve/streamSubscriptions', method='POST', headers=['Amazon-Ads-AccountId', 'Amazon-Advertising-API-Scope'])
    def retrieve_stream_subscriptions(self, **kwargs) -> ApiResponse:
        r"""
        retrieve_stream_subscriptions(body: dict) -> ApiResponse

        Amazon Ads API v1 - Retrieve StreamSubscriptions (operationId: AdsApiv1RetrieveStreamSubscription)

        Fetch a specific subscription by Id Note: trailing slash in request uri is not allowed

        Request Body [Required]
            | **accessRequestedAccounts** (list<StreamSubscriptionRetrieveAccessRequestedAccountItem>) : [required] 1..2000 items
                | oneOf **advertiserAccountId** (string) : [required]
            | **streamSubscriptionIds** (list<string>) : [required] 1..1 items

        Returns
            ApiResponse (207)

            | **error** (list<ErrorsIndex>) : [optional] 0..1 items
                | **errors** (list<Error>) : [required] 1..20 items
                    | **code** (ErrorCode) : [required] Enum [ BAD_REQUEST, CONFLICT, FORBIDDEN, INTERNAL_ERROR, NOT_FOUND, TOO_MANY_REQUESTS, UNAUTHORIZED ]
                    | **fieldLocation** (string) : [optional]
                    | **message** (string) : [required]
                | **index** (int) : [required] range 0..0 int32
            | **success** (list<StreamSubscriptionMultiStatusSuccess>) : [optional] 0..1 items
                | **index** (int) : [required] range 0..0 int32
                | **streamSubscription** (StreamSubscription) : [required]
                    | **configuration** (StreamSubscriptionConfiguration) : [required]
                        | oneOf **dataset** (StreamSubscriptionDatasetConfiguration) : [required] A subscription configuration that specifies the versioned dataset to subscribe to.
                            | **datasetId** (string) : [required] The stream dataset this subscription delivers data for.
                    | **creationDateTime** (string) : [required] ISO8601 Timestamp. date-time
                    | **destination** (StreamSubscriptionDestination) : [required]
                        | oneOf **s3Destination** (S3Destination) : [required] A destination that delivers stream data to an Amazon S3 bucket, along with an SQS notification destination.
                            | **bucketArn** (string) : [required] The ARN of the Amazon S3 bucket that stream data is delivered to.
                            | **notification** (SqsDestination) : [required]
                                | **queueArn** (string) : [required]
                    | **lastUpdatedDateTime** (string) : [required] ISO8601 Timestamp. date-time
                    | **status** (SubscriptionStatus) : [required] The lifecycle status of a stream subscription. Enum [ ACTIVE, ARCHIVED, SUSPENDED ]
                    | **streamSubscriptionId** (string) : [required]

            207 MultiStatus: inspect ``error`` and ``success`` in the payload
            to know which items succeeded and which failed.

        Headers
            | **Amazon-Ads-ClientId** (string) : [required] The identifier of a client associated with a 'Login with Amazon' account.

        Requires one of these permissions:
            ManagerAccount_Dev, advertiser_campaign_edit, nemo_report_view, MasterAccount_Viewer, MA_ReadOnly, advertiser_campaign_view, reports_edit, view_performance_dashboard, MasterAccount_Manager, nemo_report_edit
        """
        schema_version = 'application/json'
        headers = {"Accept": schema_version, "Content-Type": schema_version}
        account_id = kwargs.pop('account_id', None)
        if account_id:
            headers["Amazon-Ads-AccountId"] = account_id
        return self._request(kwargs.pop('path'), data=Utils.convert_body(kwargs.pop('body'), False), params=kwargs, headers=headers)
