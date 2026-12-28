from ad_api.base import Client, sp_endpoint, ApiResponse, Utils


class LocationIndexes(Client):
    r"""
    Manage Smart Location Indexes for a campaign.

    A Smart Location Index is a named dataset that maps postal codes to index
    values, expressing relative audience quality or sales potential for one
    advertiser. The values are supplied by the caller; the service only stores
    and serves them for smart location targeting.

    Writes are asynchronous. Creating or updating an index leaves it in PENDING
    until the service has processed the data, and only then does it read ENABLED
    and become usable for targeting. An index that fails processing carries
    FAILED, or UPDATE_FAILED when it was an existing index being rewritten.

    The contract requires one of advertiser_campaign_edit, campaign_edit,
    dsp_campaign_edit or MasterAccount_Manager to write, and campaign_view
    among others to read. On a Sponsored Ads seller profile this family is not
    reachable: a probe answers 401 Customer <id> is not authorized to access
    account, even though campaign_view is declared as enough.
    """

    @sp_endpoint('/adsApi/v1/create/locationIndexes', method='POST', headers=['Amazon-Ads-AccountId'])
    def create_location_index(self, **kwargs) -> ApiResponse:
        r"""
        Creates one or more Smart Location Indexes.

        The index is processed asynchronously: it arrives with status PENDING and
        only turns ENABLED once the service has read the data.

        Request body
            | **locationIndexes** (array): [required] one or more indexes.
                | **indexName** (string): [required] the name of the index.
                | **indexData** (dict): [required] the values.
                | **campaignId** (string): the campaign the index belongs to.
                | **countryCode** (string): one of AU, BE, BR, CA, DE, ES, FR,
                  GB, IE, IN, IT, JP, MX, NL, SE, TR, US.

        Returns:
            | ApiResponse

        OperationId: CreateLocationIndex

        Returns (207)
            | **error** (list<ErrorsIndex>) : [optional] 0..10 items
            | **success** (list<LocationIndexMultiStatusSuccess>) : [optional] 0..10 items

        Headers
            | **Amazon-Ads-AccountId** (string) : [optional] The identifier of an Amazon Ads Advertiser Account.
            | **Amazon-Ads-ClientId** (string) : [required] The identifier of a client associated with a 'Login with Amazon' account.
            | **Amazon-Ads-Manager-AccountId** (string) : [optional] The identifier of an Amazon Ads Manager Account.

        Requires one of these permissions:
            advertiser_campaign_edit, campaign_edit, dsp_campaign_edit,
            MasterAccount_Manager
        """
        schema_version = 'application/json'
        headers = {"Accept": schema_version, "Content-Type": schema_version}

        # Optional account headers, taken from kwargs and removed before the
        # call is built: left in kwargs they would travel in the query string.
        account_id = kwargs.pop('account_id', None)
        manager_account_id = kwargs.pop('manager_account_id', None)
        if account_id:
            headers["Amazon-Ads-AccountId"] = account_id
        if manager_account_id:
            headers["Amazon-Ads-Manager-AccountId"] = manager_account_id

        return self._request(kwargs.pop('path'), data=Utils.convert_body(kwargs.pop('body'), False), params=kwargs, headers=headers)

    @sp_endpoint('/adsApi/v1/locationIndexes', method='GET', headers=['Amazon-Ads-AccountId'])
    def list_location_indexes(self, **kwargs) -> ApiResponse:
        r"""
        Lists every Smart Location Index of the advertiser, with its status.

        Answers a page and a nextToken; when that token is empty there are no
        more pages.

        Keyword Args
            | **maxResults** (int): page size.
            | **nextToken** (string): the token from the previous page.
            | **account_id** (string) -> Amazon-Ads-AccountId header.
            | **manager_account_id** (string) -> Amazon-Ads-Manager-AccountId.

        This family does not declare Amazon-Advertising-API-Scope in its
        contract, and the Scope the client sends does not help: without one of
        the two account headers the route answers 401, with or without Scope
        (measured 2026-11-15). Either header alone unlocks it; both together
        answer 400, the same Multi marketplace query refusal.

        The call returns None when the request fails: an empty
        locationIndexes list is a working call on an account with no indexes
        created, which is not the same thing.

        Returns:
            | ApiResponse
                | **locationIndexes** (array), **nextToken** (string)

        OperationId: ListLocationIndex

        Headers
            | **Amazon-Ads-ClientId** (string) : [required] The identifier of a client associated with a 'Login with Amazon' account.

        Requires one of these permissions:
            advertiser_campaign_edit, MasterAccount_Viewer, dsp_campaign_view,
            campaign_view, advertiser_campaign_view, campaign_edit,
            dsp_campaign_edit, MasterAccount_Manager
        """
        schema_version = 'application/json'
        headers = {"Accept": schema_version, "Content-Type": schema_version}

        # Optional account headers, taken from kwargs and removed before the
        # query is built: left in kwargs they would travel in the query string.
        account_id = kwargs.pop('account_id', None)
        manager_account_id = kwargs.pop('manager_account_id', None)
        if account_id:
            headers["Amazon-Ads-AccountId"] = account_id
        if manager_account_id:
            headers["Amazon-Ads-Manager-AccountId"] = manager_account_id

        return self._request(kwargs.pop('path'), params=kwargs, headers=headers)

    @sp_endpoint('/adsApi/v1/retrieve/locationIndexes', method='POST', headers=['Amazon-Ads-AccountId'])
    def retrieve_location_indexes(self, **kwargs) -> ApiResponse:
        r"""
        retrieve_location_indexes(body: dict) -> ApiResponse

        Amazon Ads API v1 - Retrieve Location Indexes (operationId: RetrieveLocationIndex)

        Reads one or more Smart Location Indexes by id.

        An index still in PENDING is being processed and cannot yet be used for

        Retrieve one or more Smart Location Indexes by ID. Returns the current
        metadata and processing status for each requested index. An index with
        status PENDING is still being processed and is not yet available for use in
        smart location targeting.

        Request Body [Required]
            | **indexIds** (list<string>) : [required] 1..10 items

        Returns
            ApiResponse (207)

            | **error** (list<ErrorsIndex>) : [optional] 0..10 items
            | **success** (list<LocationIndexMultiStatusSuccess>) : [optional] 0..10 items
                | **index** (int) : [required] range 0..9; int32
                | **locationIndex** (LocationIndex) : [required]

            207 MultiStatus: inspect ``error`` and ``success`` in the payload
            to know which items succeeded and which failed.

        Headers
            | **Amazon-Ads-AccountId** (string) : [optional] The identifier of an Amazon Ads Advertiser Account.
            | **Amazon-Ads-ClientId** (string) : [required] The identifier of a client associated with a 'Login with Amazon' account.
            | **Amazon-Ads-Manager-AccountId** (string) : [optional] The identifier of an Amazon Ads Manager Account.

        Requires one of these permissions:
            advertiser_campaign_edit, MasterAccount_Viewer, dsp_campaign_view,
            campaign_view, advertiser_campaign_view, campaign_edit,
            dsp_campaign_edit, MasterAccount_Manager
        """
        schema_version = 'application/json'
        headers = {"Accept": schema_version, "Content-Type": schema_version}

        # Optional account headers, taken from kwargs and removed before the
        # call is built: left in kwargs they would travel in the query string.
        account_id = kwargs.pop('account_id', None)
        manager_account_id = kwargs.pop('manager_account_id', None)
        if account_id:
            headers["Amazon-Ads-AccountId"] = account_id
        if manager_account_id:
            headers["Amazon-Ads-Manager-AccountId"] = manager_account_id

        return self._request(kwargs.pop('path'), data=Utils.convert_body(kwargs.pop('body'), False), params=kwargs, headers=headers)

    @sp_endpoint('/adsApi/v1/update/locationIndexes', method='POST', headers=['Amazon-Ads-AccountId'])
    def update_location_indexes(self, **kwargs) -> ApiResponse:
        r"""
        update_location_indexes(body: dict) -> ApiResponse

        Amazon Ads API v1 - Update Location Indexes (operationId: UpdateLocationIndex)

        Replaces the data of existing Smart Location Indexes.

        The supplied values replace the ones the index held. The update is

        Update the data for an existing Smart Location Index. Replaces the index's
        postal code values with the provided dataset. The update is processed
        asynchronously; the index status will return to PENDING until the new data
        has been fully processed.

        Request Body [Required]
            | **locationIndexes** (list<LocationIndexUpdate>) : [required] 1..10 items
                | **indexData** (UpdateIndexValues) : [optional]
                | **indexId** (string) : [required] The identifier of the location index.

        Returns
            ApiResponse (207)

            | **error** (list<ErrorsIndex>) : [optional] 0..10 items
            | **success** (list<LocationIndexMultiStatusSuccess>) : [optional] 0..10 items
                | **index** (int) : [required] range 0..9; int32
                | **locationIndex** (LocationIndex) : [required]

            207 MultiStatus: inspect ``error`` and ``success`` in the payload
            to know which items succeeded and which failed.

        Headers
            | **Amazon-Ads-AccountId** (string) : [optional] The identifier of an Amazon Ads Advertiser Account.
            | **Amazon-Ads-ClientId** (string) : [required] The identifier of a client associated with a 'Login with Amazon' account.
            | **Amazon-Ads-Manager-AccountId** (string) : [optional] The identifier of an Amazon Ads Manager Account.

        Requires one of these permissions:
            advertiser_campaign_edit, campaign_edit, dsp_campaign_edit,
            MasterAccount_Manager
        """
        schema_version = 'application/json'
        headers = {"Accept": schema_version, "Content-Type": schema_version}

        # Optional account headers, taken from kwargs and removed before the
        # call is built: left in kwargs they would travel in the query string.
        account_id = kwargs.pop('account_id', None)
        manager_account_id = kwargs.pop('manager_account_id', None)
        if account_id:
            headers["Amazon-Ads-AccountId"] = account_id
        if manager_account_id:
            headers["Amazon-Ads-Manager-AccountId"] = manager_account_id

        return self._request(kwargs.pop('path'), data=Utils.convert_body(kwargs.pop('body'), False), params=kwargs, headers=headers)
