from ad_api.base import Client, sp_endpoint, ApiResponse, Utils


class Commitments(Client):
    r"""
    Commitments(account='default', marketplace: Marketplaces = Marketplaces.EU, credentials=None, debug=False)

    Amazon Ads API v1 - unified Commitments endpoints

    The v1 API is not split by product: calls go to the same
    ``/adsApi/v1/...`` resource family. See each method for the
    request body, headers and permissions its contract declares.

    List, query, retrieve and update declare only Amazon-Ads-ClientId
    in the contract; they are marked Scope+AccountId following
    CommitmentSpends, where a profile id was required in practice.
    Create declares the Manager variant Amazon-Ads-Manager-AccountId
    and Scope, both optional, and is marked with the canonical Manager
    header the client sends, plus Scope.
    """

    @sp_endpoint('/adsApi/v1/commitments', method='GET', headers=['Amazon-Ads-AccountId', 'Amazon-Advertising-API-Scope'])
    def list_commitments(self, **kwargs) -> ApiResponse:
        r"""
        list_commitments() -> ApiResponse

        Amazon Ads API v1 - List Commitments (operationId: ListCommitment)

        List commitments

        The contract declares only Amazon-Ads-ClientId; marked Scope+AccountId following CommitmentSpends, where a profile id was required in practice.

        Query parameters
            | **nextToken** (string) : [optional]
            | **maxResults** (int) : [optional] default 100 range 10..1000 int32

        Request Body
            No request body.

        Returns
            ApiResponse (200)

            | **commitments** (list<Commitment>) : [optional] 0..1000 items
                | **adProduct** (AdProduct) : [optional] Enum [ AMAZON_DSP ]
                | **advertiserIds** (list<string>) : [optional] Advertiser IDs associated with the commitment. 0..1000 items
                | **campaignIds** (list<string>) : [optional] Campaign IDs associated with the commitment. 0..1000 items
                | **commitmentId** (string) : [required] A unique identifier for the commitment.
                | **commitmentName** (string) : [required] The name of the commitment.
                | **committedSpend** (float) : [required] The total committed spend for the commitment. double
                | **currencyCode** (CurrencyCode) : [required] Enum [ AED, AUD, BRL, CAD, DKK, EUR, GBP, INR, JPY, MXN, NOK, NZD, SAR, SEK, SGD, TRY, USD ]
                | **dealIds** (list<string>) : [optional] Deal IDs associated with the commitment. 0..1000 items
                | **endDateTime** (string) : [required] The end date and time of the commitment. date-time
                | **fulfillmentLevel** (FulfillmentLevel) : [required] Enum [ LEVEL_0, LEVEL_5 ]
                | **spendCalculationMode** (SpendCalculationMode) : [required] Enum [ ADVERTISER_ACCOUNT, CAMPAIGN, MANAGER_ACCOUNT ]
                | **startDateTime** (string) : [required] The start date and time of the commitment. date-time
            | **nextToken** (string) : [optional]

        Headers
            | **Amazon-Ads-ClientId** (string) : [required] The identifier of a client associated with a 'Login with Amazon' account.

        Requires one of these permissions:
            []
        """
        schema_version = 'application/json'
        headers = {"Accept": schema_version, "Content-Type": schema_version}
        account_id = kwargs.pop('account_id', None)
        if account_id:
            headers["Amazon-Ads-AccountId"] = account_id
        return self._request(kwargs.pop('path'), params=kwargs, headers=headers)

    @sp_endpoint('/adsApi/v1/create/commitments', method='POST', headers=['Amazon-Advertising-API-Manager-Account', 'Amazon-Advertising-API-Scope'])
    def create_commitments(self, **kwargs) -> ApiResponse:
        r"""
        create_commitments(body: dict) -> ApiResponse

        Amazon Ads API v1 - Create Commitments (operationId: CreateCommitment)

        Create commitments

        The contract declares the Manager variant Amazon-Ads-Manager-AccountId and Scope, both optional; marked with the canonical Manager header the client sends, plus Scope.

        Request Body [Required]
            | **commitments** (list<CommitmentCreate>) : [required] 1..1000 items
                | **adProduct** (AdProduct) : [optional] Enum [ AMAZON_DSP ]
                | **advertiserIds** (list<string>) : [optional] Advertiser IDs associated with the commitment. 0..1000 items
                | **campaignIds** (list<string>) : [optional] Campaign IDs associated with the commitment. 0..1000 items
                | **commitmentName** (string) : [required] The name of the commitment.
                | **committedSpend** (float) : [required] The total committed spend for the commitment. double
                | **currencyCode** (CurrencyCode) : [required] Enum [ AED, AUD, BRL, CAD, DKK, EUR, GBP, INR, JPY, MXN, NOK, NZD, SAR, SEK, SGD, TRY, USD ]
                | **dealIds** (list<string>) : [optional] Deal IDs associated with the commitment. 0..1000 items
                | **endDateTime** (string) : [required] The end date and time of the commitment. date-time
                | **fulfillmentLevel** (FulfillmentLevel) : [required] Enum [ LEVEL_0, LEVEL_5 ]
                | **spendCalculationMode** (SpendCalculationMode) : [required] Enum [ ADVERTISER_ACCOUNT, CAMPAIGN, MANAGER_ACCOUNT ]
                | **startDateTime** (string) : [required] The start date and time of the commitment. date-time

        Returns
            ApiResponse (207)

            | **error** (list<ErrorsIndex>) : [optional] 0..1000 items
            | **success** (list<CommitmentMultiStatusSuccess>) : [optional] 0..1000 items
                | **commitment** (Commitment) : [required]
                    | **adProduct** (AdProduct) : [optional] Enum [ AMAZON_DSP ]
                    | **advertiserIds** (list<string>) : [optional] Advertiser IDs associated with the commitment. 0..1000 items
                    | **campaignIds** (list<string>) : [optional] Campaign IDs associated with the commitment. 0..1000 items
                    | **commitmentId** (string) : [required] A unique identifier for the commitment.
                    | **commitmentName** (string) : [required] The name of the commitment.
                    | **committedSpend** (float) : [required] The total committed spend for the commitment. double
                    | **currencyCode** (CurrencyCode) : [required] Enum [ AED, AUD, BRL, CAD, DKK, EUR, GBP, INR, JPY, MXN, NOK, NZD, SAR, SEK, SGD, TRY, USD ]
                    | **dealIds** (list<string>) : [optional] Deal IDs associated with the commitment. 0..1000 items
                    | **endDateTime** (string) : [required] The end date and time of the commitment. date-time
                    | **fulfillmentLevel** (FulfillmentLevel) : [required] Enum [ LEVEL_0, LEVEL_5 ]
                    | **spendCalculationMode** (SpendCalculationMode) : [required] Enum [ ADVERTISER_ACCOUNT, CAMPAIGN, MANAGER_ACCOUNT ]
                    | **startDateTime** (string) : [required] The start date and time of the commitment. date-time
                | **index** (int) : [required] range 0..999 int32

            207 MultiStatus: inspect ``error`` and ``success`` in the payload
            to know which items succeeded and which failed.

        Headers
            | **Amazon-Ads-ClientId** (string) : [required] The identifier of a client associated with a 'Login with Amazon' account.
            | **Amazon-Ads-Manager-AccountId** (string) : [optional] The identifier of an Amazon Ads Manager Account.
            | **Amazon-Advertising-API-Scope** (string) : [optional] The identifier of a profile associated with the advertiser account. Use GET method on Profiles resource to list profiles associated with the access token passed in the HTTP Authorization header and choose profile id profileId from the response to pass it as input.

        Requires one of these permissions:
            advertiser_campaign_edit, MasterAccount_Manager
        """
        schema_version = 'application/json'
        headers = {"Accept": schema_version, "Content-Type": schema_version}
        return self._request(kwargs.pop('path'), data=Utils.convert_body(kwargs.pop('body'), False), params=kwargs, headers=headers)

    @sp_endpoint('/adsApi/v1/query/commitments', method='POST', headers=['Amazon-Ads-AccountId', 'Amazon-Advertising-API-Scope'])
    def query_commitments(self, **kwargs) -> ApiResponse:
        r"""
        query_commitments(body: dict) -> ApiResponse

        Amazon Ads API v1 - Query Commitments (operationId: QueryCommitment)

        Query commitments with filters

        The contract declares only Amazon-Ads-ClientId; marked Scope+AccountId following CommitmentSpends, where a profile id was required in practice.

        Request Body [Optional]
            | **advertiserIdsFilter** (CommitmentAdvertiserAccountIdFilter) : [optional]
                | **include** (list<string>) : [required] 1..1000 items
            | **campaignIdsFilter** (CommitmentCampaignIdFilter) : [optional]
                | **include** (list<string>) : [required] 1..1000 items
            | **commitmentIdFilter** (CommitmentCommitmentIdFilter) : [optional]
                | **include** (list<string>) : [required] 1..100 items
            | **commitmentNameFilter** (CommitmentCommitmentNameFilter) : [optional]
                | **include** (list<string>) : [required] 1..1 items
                | **queryTermMatchType** (CommitmentCommitmentNameFilterType) : [required] Enum [ BROAD_MATCH, EXACT_MATCH ]
            | **dealIdsFilter** (CommitmentAdvertisingDealIdFilter) : [optional]
                | **include** (list<string>) : [required] 1..1000 items
            | **maxResults** (int) : [optional] default 100 range 10..1000 int32
            | **nextToken** (string) : [optional]
            | **spendCalculationModeFilter** (CommitmentSpendCalculationModeFilter) : [optional]
                | **include** (list<SpendCalculationMode>) : [required] 1..1 items Enum [ ADVERTISER_ACCOUNT, CAMPAIGN, MANAGER_ACCOUNT ]

        Returns
            ApiResponse (200)

            | **commitments** (list<Commitment>) : [optional] 0..1000 items
                | **adProduct** (AdProduct) : [optional] Enum [ AMAZON_DSP ]
                | **advertiserIds** (list<string>) : [optional] Advertiser IDs associated with the commitment. 0..1000 items
                | **campaignIds** (list<string>) : [optional] Campaign IDs associated with the commitment. 0..1000 items
                | **commitmentId** (string) : [required] A unique identifier for the commitment.
                | **commitmentName** (string) : [required] The name of the commitment.
                | **committedSpend** (float) : [required] The total committed spend for the commitment. double
                | **currencyCode** (CurrencyCode) : [required] Enum [ AED, AUD, BRL, CAD, DKK, EUR, GBP, INR, JPY, MXN, NOK, NZD, SAR, SEK, SGD, TRY, USD ]
                | **dealIds** (list<string>) : [optional] Deal IDs associated with the commitment. 0..1000 items
                | **endDateTime** (string) : [required] The end date and time of the commitment. date-time
                | **fulfillmentLevel** (FulfillmentLevel) : [required] Enum [ LEVEL_0, LEVEL_5 ]
                | **spendCalculationMode** (SpendCalculationMode) : [required] Enum [ ADVERTISER_ACCOUNT, CAMPAIGN, MANAGER_ACCOUNT ]
                | **startDateTime** (string) : [required] The start date and time of the commitment. date-time
            | **nextToken** (string) : [optional]

        Headers
            | **Amazon-Ads-ClientId** (string) : [required] The identifier of a client associated with a 'Login with Amazon' account.

        Requires one of these permissions:
            []
        """
        schema_version = 'application/json'
        headers = {"Accept": schema_version, "Content-Type": schema_version}
        account_id = kwargs.pop('account_id', None)
        if account_id:
            headers["Amazon-Ads-AccountId"] = account_id
        body = kwargs.pop('body', None)
        return self._request(
            kwargs.pop('path'),
            params=kwargs,
            headers=headers,
            **({'data': Utils.convert_body(body, False)} if body is not None else {})
        )

    @sp_endpoint('/adsApi/v1/retrieve/commitments', method='POST', headers=['Amazon-Ads-AccountId', 'Amazon-Advertising-API-Scope'])
    def retrieve_commitments(self, **kwargs) -> ApiResponse:
        r"""
        retrieve_commitments(body: dict) -> ApiResponse

        Amazon Ads API v1 - Retrieve Commitments (operationId: RetrieveCommitment)

        Get Commitments

        The contract declares only Amazon-Ads-ClientId; marked Scope+AccountId following CommitmentSpends, where a profile id was required in practice.

        Request Body [Required]
            | **commitmentIds** (list<string>) : [required] 1..1000 items

        Returns
            ApiResponse (207)

            | **error** (list<ErrorsIndex>) : [optional] 0..1000 items
            | **success** (list<CommitmentMultiStatusSuccess>) : [optional] 0..1000 items
                | **commitment** (Commitment) : [required]
                    | **adProduct** (AdProduct) : [optional] Enum [ AMAZON_DSP ]
                    | **advertiserIds** (list<string>) : [optional] Advertiser IDs associated with the commitment. 0..1000 items
                    | **campaignIds** (list<string>) : [optional] Campaign IDs associated with the commitment. 0..1000 items
                    | **commitmentId** (string) : [required] A unique identifier for the commitment.
                    | **commitmentName** (string) : [required] The name of the commitment.
                    | **committedSpend** (float) : [required] The total committed spend for the commitment. double
                    | **currencyCode** (CurrencyCode) : [required] Enum [ AED, AUD, BRL, CAD, DKK, EUR, GBP, INR, JPY, MXN, NOK, NZD, SAR, SEK, SGD, TRY, USD ]
                    | **dealIds** (list<string>) : [optional] Deal IDs associated with the commitment. 0..1000 items
                    | **endDateTime** (string) : [required] The end date and time of the commitment. date-time
                    | **fulfillmentLevel** (FulfillmentLevel) : [required] Enum [ LEVEL_0, LEVEL_5 ]
                    | **spendCalculationMode** (SpendCalculationMode) : [required] Enum [ ADVERTISER_ACCOUNT, CAMPAIGN, MANAGER_ACCOUNT ]
                    | **startDateTime** (string) : [required] The start date and time of the commitment. date-time
                | **index** (int) : [required] range 0..999 int32

            207 MultiStatus: inspect ``error`` and ``success`` in the payload
            to know which items succeeded and which failed.

        Headers
            | **Amazon-Ads-ClientId** (string) : [required] The identifier of a client associated with a 'Login with Amazon' account.

        Requires one of these permissions:
            []
        """
        schema_version = 'application/json'
        headers = {"Accept": schema_version, "Content-Type": schema_version}
        account_id = kwargs.pop('account_id', None)
        if account_id:
            headers["Amazon-Ads-AccountId"] = account_id
        return self._request(kwargs.pop('path'), data=Utils.convert_body(kwargs.pop('body'), False), params=kwargs, headers=headers)

    @sp_endpoint('/adsApi/v1/update/commitments', method='POST', headers=['Amazon-Ads-AccountId', 'Amazon-Advertising-API-Scope'])
    def update_commitments(self, **kwargs) -> ApiResponse:
        r"""
        update_commitments(body: dict) -> ApiResponse

        Amazon Ads API v1 - Update Commitments (operationId: UpdateCommitment)

        Update commitments

        The contract declares only Amazon-Ads-ClientId; marked Scope+AccountId following CommitmentSpends, where a profile id was required in practice.

        Request Body [Required]
            | **commitments** (list<CommitmentUpdate>) : [required] 1..1000 items
                | **adProduct** (AdProduct) : [optional] Enum [ AMAZON_DSP ]
                | **advertiserIds** (list<string>) : [optional] Advertiser IDs associated with the commitment. 0..1000 items
                | **campaignIds** (list<string>) : [optional] Campaign IDs associated with the commitment. 0..1000 items
                | **commitmentId** (string) : [required] A unique identifier for the commitment.
                | **commitmentName** (string) : [optional] The name of the commitment.
                | **committedSpend** (float) : [optional] The total committed spend for the commitment. double
                | **currencyCode** (CurrencyCode) : [optional] Enum [ AED, AUD, BRL, CAD, DKK, EUR, GBP, INR, JPY, MXN, NOK, NZD, SAR, SEK, SGD, TRY, USD ]
                | **dealIds** (list<string>) : [optional] Deal IDs associated with the commitment. 0..1000 items
                | **endDateTime** (string) : [optional] The end date and time of the commitment. date-time
                | **fulfillmentLevel** (FulfillmentLevel) : [optional] Enum [ LEVEL_0, LEVEL_5 ]
                | **spendCalculationMode** (SpendCalculationMode) : [optional] Enum [ ADVERTISER_ACCOUNT, CAMPAIGN, MANAGER_ACCOUNT ]
                | **startDateTime** (string) : [optional] The start date and time of the commitment. date-time

        Returns
            ApiResponse (207)

            | **error** (list<ErrorsIndex>) : [optional] 0..1000 items
            | **success** (list<CommitmentMultiStatusSuccess>) : [optional] 0..1000 items
                | **commitment** (Commitment) : [required]
                    | **adProduct** (AdProduct) : [optional] Enum [ AMAZON_DSP ]
                    | **advertiserIds** (list<string>) : [optional] Advertiser IDs associated with the commitment. 0..1000 items
                    | **campaignIds** (list<string>) : [optional] Campaign IDs associated with the commitment. 0..1000 items
                    | **commitmentId** (string) : [required] A unique identifier for the commitment.
                    | **commitmentName** (string) : [required] The name of the commitment.
                    | **committedSpend** (float) : [required] The total committed spend for the commitment. double
                    | **currencyCode** (CurrencyCode) : [required] Enum [ AED, AUD, BRL, CAD, DKK, EUR, GBP, INR, JPY, MXN, NOK, NZD, SAR, SEK, SGD, TRY, USD ]
                    | **dealIds** (list<string>) : [optional] Deal IDs associated with the commitment. 0..1000 items
                    | **endDateTime** (string) : [required] The end date and time of the commitment. date-time
                    | **fulfillmentLevel** (FulfillmentLevel) : [required] Enum [ LEVEL_0, LEVEL_5 ]
                    | **spendCalculationMode** (SpendCalculationMode) : [required] Enum [ ADVERTISER_ACCOUNT, CAMPAIGN, MANAGER_ACCOUNT ]
                    | **startDateTime** (string) : [required] The start date and time of the commitment. date-time
                | **index** (int) : [required] range 0..999 int32

            207 MultiStatus: inspect ``error`` and ``success`` in the payload
            to know which items succeeded and which failed.

        Headers
            | **Amazon-Ads-ClientId** (string) : [required] The identifier of a client associated with a 'Login with Amazon' account.

        Requires one of these permissions:
            []
        """
        schema_version = 'application/json'
        headers = {"Accept": schema_version, "Content-Type": schema_version}
        account_id = kwargs.pop('account_id', None)
        if account_id:
            headers["Amazon-Ads-AccountId"] = account_id
        return self._request(kwargs.pop('path'), data=Utils.convert_body(kwargs.pop('body'), False), params=kwargs, headers=headers)
