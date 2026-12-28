from ad_api.base import Client, sp_endpoint, ApiResponse, Utils

class SupplierProposals(Client):
    r"""
    SupplierProposals(account='default', marketplace: Marketplaces = Marketplaces.EU, credentials=None, debug=False)

    Amazon Ads API v1 - unified SupplierProposals endpoints

    The v1 API is not split by product: calls go to the same
    ``/adsApi/v1/...`` resource family. See each method for the
    request body, headers and permissions its contract declares.

    The contract declares AccountId and the Manager variant
    Amazon-Ads-Manager-AccountId, both optional; marked with
    the canonical Manager header the client sends.
    """

    # Contract declares AccountId and the Manager variant
    # Amazon-Ads-Manager-AccountId; marked with the canonical
    # Manager header the client sends.
    @sp_endpoint('/adsApi/v1/create/supplierProposals', method='POST', headers=['Amazon-Ads-AccountId', 'Amazon-Advertising-API-Manager-Account'])
    def create_supplier_proposals(self, **kwargs) -> ApiResponse:
        r"""
        create_supplier_proposals(body: dict) -> ApiResponse

        Amazon Ads API v1 - Create SupplierProposals (operationId: CreateSupplierProposal)

        Create supplier proposal

        Request Body [Required]
            | **supplierProposals** (list<SupplierProposalCreate>) : [required] 1..10 items
                | **adProduct** (AdProduct) : [optional] Enum [ AMAZON_DSP ]
                | **advertiserAccountId** (string) : [optional] The ADSP advertiserId for this proposal. If advertiserId is null, then we treat it as manager account level proposal.
                | **countries** (list<CountryCode>) : [optional] The country this proposal is located. Enum [ AD, AE, AF, AG, AI, AR, AT, AU, BE, BG, BH, BR, CA, CH, CL, CO, CR, CY, CZ, DE, DK, DO, DZ, EC, EE, EG, ES, FI, FR, GB, GR, GT, HK, HN, HR, HU, ID, IE, IL, IN, IT, JM, JP, KR, KW, LT, LU, LV, MA, MX, MY, NL, NO, NZ, PA, PE, PH, PK, PL, PR, PT, PY, QA, RO, SA, SE, SG, SK, SV, TH, TN, TR, TW, US, UY, VN, ZA ] 0..49 items
                | **externalProposalId** (string) : [optional] The external proposal identifier from the supplier system.
                | **name** (string) : [required] The user provided proposal name. pattern ^[ -:<-z|]+$
                | **notes** (list<CreateNotes>) : [optional] User provided notes for this proposal. 0..49 items
                    | **note** (string) : [required] The note content.
                    | **origin** (NoteOrigin) : [required] Enum [ BUYER, SUPPLIER ]
                | **state** (CreateState) : [optional] The user defined state for the resource. For ADSP, campaign and ad group resources can only be created in the PAUSED state and must be updated to ENABLED to activate for delivery. Enum [ DRAFT, PROPOSED ]
                | **stateReason** (CreateSupplierStateReason) : [optional] Additional context for a resource's lifecycle state.
                    | **archiveReason** (SupplierArchiveReason) : [optional] Enum [ CREATED_ACCIDENTALLY, CREATED_FOR_TESTING, DUPLICATE, NEGOTIATIONS_TERMINATED, NOT_DELIVERING, PROLONGED_PAUSE, UNDERDELIVERING ]
                    | **description** (string) : [optional] A free text description providing context for the state.
                | **supplierProposalDestinationId** (string) : [optional] The supplier proposal destination identifier.
                | **supplierProposalExtension** (CreateSupplierProposalExtension) : [optional]
                    | oneOf **amazonMediaExtension** (CreateAmazonMediaExtension) : [required] Amazon Media specific proposal attributes.
                    | oneOf **amazonPublisherCloudExtension** (CreateAmazonPublisherCloudExtension) : [required] Target based on Amazon Publisher Service proposal attributes.
                    | oneOf **amazonPublisherDirectExtension** (CreateAmazonPublisherDirectExtension) : [required] Target based on Amazon Publisher Service proposal attributes.
                | **supplierProposalType** (SupplierProposalType) : [optional] Enum [ AMAZON_MEDIA, AMAZON_PUBLISHER_CLOUD, AMAZON_PUBLISHER_DIRECT ]

        Returns
            ApiResponse (207)

            | **error** (list<ErrorsIndex>) : [optional] 0..10 items
                | **errors** (list<Error>) : [required] 1..20 items
                    | **code** (ErrorCode) : [required] Enum [ BAD_REQUEST, FORBIDDEN, INTERNAL_ERROR, NOT_FOUND, TOO_MANY_REQUESTS, UNAUTHORIZED ]
                    | **fieldLocation** (string) : [optional]
                    | **message** (string) : [required]
                | **index** (int) : [required] range 0..14 int32
            | **success** (list<SupplierProposalMultiStatusSuccess>) : [optional] 0..10 items
                | **index** (int) : [required] range 0..9 int32
                | **supplierProposal** (SupplierProposal) : [required]
                    | **adProduct** (AdProduct) : [optional] Enum [ AMAZON_DSP ]
                    | **advertiserAccountId** (string) : [optional] The ADSP advertiserId for this proposal. If advertiserId is null, then we treat it as manager account level proposal.
                    | **countries** (list<CountryCode>) : [optional] The country this proposal is located. Enum [ AD, AE, AF, AG, AI, AR, AT, AU, BE, BG, BH, BR, CA, CH, CL, CO, CR, CY, CZ, DE, DK, DO, DZ, EC, EE, EG, ES, FI, FR, GB, GR, GT, HK, HN, HR, HU, ID, IE, IL, IN, IT, JM, JP, KR, KW, LT, LU, LV, MA, MX, MY, NL, NO, NZ, PA, PE, PH, PK, PL, PR, PT, PY, QA, RO, SA, SE, SG, SK, SV, TH, TN, TR, TW, US, UY, VN, ZA ] 0..49 items
                    | **creationDateTime** (string) : [required] The date time that the proposal was created. date-time
                    | **endDateTime** (string) : [optional] The proposal end date. date-time
                    | **externalProposalId** (string) : [optional] The external proposal identifier from the supplier system.
                    | **lastUpdatedDateTime** (string) : [required] The date time that the proposal was last updated. date-time
                    | **name** (string) : [required] The user provided proposal name. pattern ^[ -:<-z|]+$
                    | **notes** (list<Notes>) : [optional] User provided notes for this proposal. 0..49 items
                        | **note** (string) : [required] The note content.
                        | **origin** (NoteOrigin) : [required] Enum [ BUYER, SUPPLIER ]
                    | **startDateTime** (string) : [optional] The proposal start date. date-time
                    | **state** (State) : [optional] The user defined state for the resource. For ADSP, campaign and ad group resources can only be created in the PAUSED state and must be updated to ENABLED to activate for delivery. Enum [ ARCHIVED, DRAFT, PROPOSED ]
                    | **stateReason** (SupplierStateReason) : [optional] Additional context for a resource's lifecycle state.
                        | **archiveReason** (SupplierArchiveReason) : [optional] Enum [ CREATED_ACCIDENTALLY, CREATED_FOR_TESTING, DUPLICATE, NEGOTIATIONS_TERMINATED, NOT_DELIVERING, PROLONGED_PAUSE, UNDERDELIVERING ]
                        | **description** (string) : [optional] A free text description providing context for the state.
                    | **status** (SupplierProposalStatus) : [required] Enum [ CANCELLED, COUNTER_DRAFT, DRAFT, PENDING, REJECTED, REVIEWED, REVIEWED_PARTIAL, SUPPLIER_REVIEWED ]
                    | **supplierProposalDestinationId** (string) : [optional] The supplier proposal destination identifier.
                    | **supplierProposalExtension** (SupplierProposalExtension) : [optional]
                        | oneOf **amazonMediaExtension** (AmazonMediaExtension) : [required] Amazon Media specific proposal attributes.
                        | oneOf **amazonPublisherCloudExtension** (AmazonPublisherCloudExtension) : [required] Target based on Amazon Publisher Service proposal attributes.
                        | oneOf **amazonPublisherDirectExtension** (AmazonPublisherDirectExtension) : [required] Target based on Amazon Publisher Service proposal attributes.
                    | **supplierProposalId** (string) : [required] The unique identifier for the proposal.
                    | **supplierProposalType** (SupplierProposalType) : [optional] Enum [ AMAZON_MEDIA, AMAZON_PUBLISHER_CLOUD, AMAZON_PUBLISHER_DIRECT ]
                    | **supplierProposedDealIds** (list<string>) : [optional] The proposed deals associated with this proposal. 0..15 items
                    | **version** (int) : [required] The version number of the proposal. int32

            207 MultiStatus: inspect ``error`` and ``success`` in the payload
            to know which items succeeded and which failed.

        Headers
            | **Amazon-Ads-AccountId** (string) : [optional] The identifier of an Amazon Ads Advertiser Account.
            | **Amazon-Ads-ClientId** (string) : [required] The identifier of a client associated with a 'Login with Amazon' account.
            | **Amazon-Ads-Manager-AccountId** (string) : [optional] The identifier of an Amazon Ads Manager Account.

        Requires one of these permissions:
            inventory_edit
        """
        schema_version = 'application/json'
        headers = {"Accept": schema_version, "Content-Type": schema_version}
        account_id = kwargs.pop('account_id', None)
        if account_id:
            headers["Amazon-Ads-AccountId"] = account_id
        return self._request(kwargs.pop('path'), data=Utils.convert_body(kwargs.pop('body'), False), params=kwargs, headers=headers)

    # Contract declares AccountId and the Manager variant
    # Amazon-Ads-Manager-AccountId; marked with the canonical
    # Manager header the client sends.
    @sp_endpoint('/adsApi/v1/query/supplierProposals', method='POST', headers=['Amazon-Ads-AccountId', 'Amazon-Advertising-API-Manager-Account'])
    def query_supplier_proposals(self, **kwargs) -> ApiResponse:
        r"""
        query_supplier_proposals(body: dict) -> ApiResponse

        Amazon Ads API v1 - Query SupplierProposals (operationId: QuerySupplierProposal)

        Query supplier proposal

        Request Body [Required]
            | **adProductFilter** (SupplierProposalAdProductFilter) : [required]
                | **include** (list<AdProduct>) : [required] Enum [ AMAZON_DSP ] 1..1 items
            | **advertiserAccountIdFilter** (SupplierProposalAdvertiserAccountIdFilter) : [optional]
                | **include** (list<string>) : [required] 1..50 items
            | **countriesFilter** (SupplierProposalCountryCodeFilter) : [optional]
                | **include** (list<CountryCode>) : [required] Enum [ AD, AE, AF, AG, AI, AR, AT, AU, BE, BG, BH, BR, CA, CH, CL, CO, CR, CY, CZ, DE, DK, DO, DZ, EC, EE, EG, ES, FI, FR, GB, GR, GT, HK, HN, HR, HU, ID, IE, IL, IN, IT, JM, JP, KR, KW, LT, LU, LV, MA, MX, MY, NL, NO, NZ, PA, PE, PH, PK, PL, PR, PT, PY, QA, RO, SA, SE, SG, SK, SV, TH, TN, TR, TW, US, UY, VN, ZA ] 1..50 items
            | **endDateTimeFilter** (SupplierProposalEndDateTimeFilter) : [optional]
                | **include** (list<string>) : [required] date-time 1..2 items
            | **maxResults** (int) : [optional] default 10 range 1..1000 int32
            | **nameFilter** (SupplierProposalSupplierNameFilter) : [optional]
                | **include** (list<string>) : [required] 1..50 items
            | **nextToken** (string) : [optional]
            | **sort** (list<SupplierProposalSortOption>) : [optional] 0..7 items
                | **by** (SupplierProposalSortOptionsFields) : [required] Specify which field to order by. countries: ASCENDING,DESCENDING; endDateTime: ASCENDING,DESCENDING; lastUpdatedDateTime: ASCENDING,DESCENDING; name: ASCENDING,DESCENDING; startDateTime: ASCENDING,DESCENDING; status: ASCENDING,DESCENDING; supplierProposalId: ASCENDING,DESCENDING. Enum [ countries, endDateTime, lastUpdatedDateTime, name, startDateTime, status, supplierProposalId ]
                | **direction** (SortDirection) : [optional] Enum [ ASCENDING, DESCENDING ]
            | **startDateTimeFilter** (SupplierProposalStartDateTimeFilter) : [optional]
                | **include** (list<string>) : [required] date-time 1..2 items
            | **statusFilter** (SupplierProposalSupplierProposalStatusFilter) : [optional]
                | **include** (list<SupplierProposalStatus>) : [required] Enum [ CANCELLED, COUNTER_DRAFT, DRAFT, PENDING, REJECTED, REVIEWED, REVIEWED_PARTIAL, SUPPLIER_REVIEWED ] 1..50 items
            | **supplierProposalDestinationIdFilter** (SupplierProposalSupplierProposalDestinationIdFilter) : [optional]
                | **include** (list<string>) : [required] 1..50 items
            | **supplierProposalIdFilter** (SupplierProposalSupplierProposalIdFilter) : [optional]
                | **include** (list<string>) : [required] 1..50 items

        Returns
            ApiResponse (200)

            | **nextToken** (string) : [optional]
            | **supplierProposals** (list<SupplierProposal>) : [optional] 0..1000 items
                | **adProduct** (AdProduct) : [optional] Enum [ AMAZON_DSP ]
                | **advertiserAccountId** (string) : [optional] The ADSP advertiserId for this proposal. If advertiserId is null, then we treat it as manager account level proposal.
                | **countries** (list<CountryCode>) : [optional] The country this proposal is located. Enum [ AD, AE, AF, AG, AI, AR, AT, AU, BE, BG, BH, BR, CA, CH, CL, CO, CR, CY, CZ, DE, DK, DO, DZ, EC, EE, EG, ES, FI, FR, GB, GR, GT, HK, HN, HR, HU, ID, IE, IL, IN, IT, JM, JP, KR, KW, LT, LU, LV, MA, MX, MY, NL, NO, NZ, PA, PE, PH, PK, PL, PR, PT, PY, QA, RO, SA, SE, SG, SK, SV, TH, TN, TR, TW, US, UY, VN, ZA ] 0..49 items
                | **creationDateTime** (string) : [required] The date time that the proposal was created. date-time
                | **endDateTime** (string) : [optional] The proposal end date. date-time
                | **externalProposalId** (string) : [optional] The external proposal identifier from the supplier system.
                | **lastUpdatedDateTime** (string) : [required] The date time that the proposal was last updated. date-time
                | **name** (string) : [required] The user provided proposal name. pattern ^[ -:<-z|]+$
                | **notes** (list<Notes>) : [optional] User provided notes for this proposal. 0..49 items
                    | **note** (string) : [required] The note content.
                    | **origin** (NoteOrigin) : [required] Enum [ BUYER, SUPPLIER ]
                | **startDateTime** (string) : [optional] The proposal start date. date-time
                | **state** (State) : [optional] The user defined state for the resource. For ADSP, campaign and ad group resources can only be created in the PAUSED state and must be updated to ENABLED to activate for delivery. Enum [ ARCHIVED, DRAFT, PROPOSED ]
                | **stateReason** (SupplierStateReason) : [optional] Additional context for a resource's lifecycle state.
                    | **archiveReason** (SupplierArchiveReason) : [optional] Enum [ CREATED_ACCIDENTALLY, CREATED_FOR_TESTING, DUPLICATE, NEGOTIATIONS_TERMINATED, NOT_DELIVERING, PROLONGED_PAUSE, UNDERDELIVERING ]
                    | **description** (string) : [optional] A free text description providing context for the state.
                | **status** (SupplierProposalStatus) : [required] Enum [ CANCELLED, COUNTER_DRAFT, DRAFT, PENDING, REJECTED, REVIEWED, REVIEWED_PARTIAL, SUPPLIER_REVIEWED ]
                | **supplierProposalDestinationId** (string) : [optional] The supplier proposal destination identifier.
                | **supplierProposalExtension** (SupplierProposalExtension) : [optional]
                    | oneOf **amazonMediaExtension** (AmazonMediaExtension) : [required] Amazon Media specific proposal attributes.
                    | oneOf **amazonPublisherCloudExtension** (AmazonPublisherCloudExtension) : [required] Target based on Amazon Publisher Service proposal attributes.
                    | oneOf **amazonPublisherDirectExtension** (AmazonPublisherDirectExtension) : [required] Target based on Amazon Publisher Service proposal attributes.
                | **supplierProposalId** (string) : [required] The unique identifier for the proposal.
                | **supplierProposalType** (SupplierProposalType) : [optional] Enum [ AMAZON_MEDIA, AMAZON_PUBLISHER_CLOUD, AMAZON_PUBLISHER_DIRECT ]
                | **supplierProposedDealIds** (list<string>) : [optional] The proposed deals associated with this proposal. 0..15 items
                | **version** (int) : [required] The version number of the proposal. int32
            | **totalResults** (int) : [optional] int32

        Headers
            | **Amazon-Ads-AccountId** (string) : [optional] The identifier of an Amazon Ads Advertiser Account.
            | **Amazon-Ads-ClientId** (string) : [required] The identifier of a client associated with a 'Login with Amazon' account.
            | **Amazon-Ads-Manager-AccountId** (string) : [optional] The identifier of an Amazon Ads Manager Account.

        Requires one of these permissions:
            inventory_view
        """
        schema_version = 'application/json'
        headers = {"Accept": schema_version, "Content-Type": schema_version}
        account_id = kwargs.pop('account_id', None)
        if account_id:
            headers["Amazon-Ads-AccountId"] = account_id
        return self._request(kwargs.pop('path'), data=Utils.convert_body(kwargs.pop('body'), False), params=kwargs, headers=headers)

    # Contract declares AccountId and the Manager variant
    # Amazon-Ads-Manager-AccountId; marked with the canonical
    # Manager header the client sends.
    @sp_endpoint('/adsApi/v1/update/supplierProposals', method='POST', headers=['Amazon-Ads-AccountId', 'Amazon-Advertising-API-Manager-Account'])
    def update_supplier_proposals(self, **kwargs) -> ApiResponse:
        r"""
        update_supplier_proposals(body: dict) -> ApiResponse

        Amazon Ads API v1 - Update SupplierProposals (operationId: UpdateSupplierProposal)

        Update supplier proposal

        Request Body [Required]
            | **supplierProposals** (list<SupplierProposalUpdate>) : [required] 1..10 items
                | **adProduct** (AdProduct) : [optional] Enum [ AMAZON_DSP ]
                | **name** (string) : [optional] The user provided proposal name. pattern ^[ -:<-z|]+$
                | **notes** (list<CreateNotes>) : [optional] User provided notes for this proposal. 0..49 items
                    | **note** (string) : [required] The note content.
                    | **origin** (NoteOrigin) : [required] Enum [ BUYER, SUPPLIER ]
                | **state** (UpdateState) : [optional] The user defined state for the resource. For ADSP, campaign and ad group resources can only be created in the PAUSED state and must be updated to ENABLED to activate for delivery. Enum [ DRAFT, PROPOSED ]
                | **stateReason** (UpdateSupplierStateReason) : [optional] Additional context for a resource's lifecycle state.
                    | **archiveReason** (SupplierArchiveReason) : [optional] Enum [ CREATED_ACCIDENTALLY, CREATED_FOR_TESTING, DUPLICATE, NEGOTIATIONS_TERMINATED, NOT_DELIVERING, PROLONGED_PAUSE, UNDERDELIVERING ]
                    | **description** (string) : [optional] A free text description providing context for the state.
                | **supplierProposalDestinationId** (string) : [optional] The supplier proposal destination identifier.
                | **supplierProposalExtension** (UpdateSupplierProposalExtension) : [optional]
                    | oneOf **amazonMediaExtension** (UpdateAmazonMediaExtension) : [required] Amazon Media specific proposal attributes.
                    | oneOf **amazonPublisherCloudExtension** (UpdateAmazonPublisherCloudExtension) : [required] Target based on Amazon Publisher Service proposal attributes.
                    | oneOf **amazonPublisherDirectExtension** (UpdateAmazonPublisherDirectExtension) : [required] Target based on Amazon Publisher Service proposal attributes.
                | **supplierProposalId** (string) : [required] The unique identifier for the proposal.

        Returns
            ApiResponse (207)

            | **error** (list<ErrorsIndex>) : [optional] 0..10 items
                | **errors** (list<Error>) : [required] 1..20 items
                    | **code** (ErrorCode) : [required] Enum [ BAD_REQUEST, FORBIDDEN, INTERNAL_ERROR, NOT_FOUND, TOO_MANY_REQUESTS, UNAUTHORIZED ]
                    | **fieldLocation** (string) : [optional]
                    | **message** (string) : [required]
                | **index** (int) : [required] range 0..14 int32
            | **success** (list<SupplierProposalMultiStatusSuccess>) : [optional] 0..10 items
                | **index** (int) : [required] range 0..9 int32
                | **supplierProposal** (SupplierProposal) : [required]
                    | **adProduct** (AdProduct) : [optional] Enum [ AMAZON_DSP ]
                    | **advertiserAccountId** (string) : [optional] The ADSP advertiserId for this proposal. If advertiserId is null, then we treat it as manager account level proposal.
                    | **countries** (list<CountryCode>) : [optional] The country this proposal is located. Enum [ AD, AE, AF, AG, AI, AR, AT, AU, BE, BG, BH, BR, CA, CH, CL, CO, CR, CY, CZ, DE, DK, DO, DZ, EC, EE, EG, ES, FI, FR, GB, GR, GT, HK, HN, HR, HU, ID, IE, IL, IN, IT, JM, JP, KR, KW, LT, LU, LV, MA, MX, MY, NL, NO, NZ, PA, PE, PH, PK, PL, PR, PT, PY, QA, RO, SA, SE, SG, SK, SV, TH, TN, TR, TW, US, UY, VN, ZA ] 0..49 items
                    | **creationDateTime** (string) : [required] The date time that the proposal was created. date-time
                    | **endDateTime** (string) : [optional] The proposal end date. date-time
                    | **externalProposalId** (string) : [optional] The external proposal identifier from the supplier system.
                    | **lastUpdatedDateTime** (string) : [required] The date time that the proposal was last updated. date-time
                    | **name** (string) : [required] The user provided proposal name. pattern ^[ -:<-z|]+$
                    | **notes** (list<Notes>) : [optional] User provided notes for this proposal. 0..49 items
                        | **note** (string) : [required] The note content.
                        | **origin** (NoteOrigin) : [required] Enum [ BUYER, SUPPLIER ]
                    | **startDateTime** (string) : [optional] The proposal start date. date-time
                    | **state** (State) : [optional] The user defined state for the resource. For ADSP, campaign and ad group resources can only be created in the PAUSED state and must be updated to ENABLED to activate for delivery. Enum [ ARCHIVED, DRAFT, PROPOSED ]
                    | **stateReason** (SupplierStateReason) : [optional] Additional context for a resource's lifecycle state.
                        | **archiveReason** (SupplierArchiveReason) : [optional] Enum [ CREATED_ACCIDENTALLY, CREATED_FOR_TESTING, DUPLICATE, NEGOTIATIONS_TERMINATED, NOT_DELIVERING, PROLONGED_PAUSE, UNDERDELIVERING ]
                        | **description** (string) : [optional] A free text description providing context for the state.
                    | **status** (SupplierProposalStatus) : [required] Enum [ CANCELLED, COUNTER_DRAFT, DRAFT, PENDING, REJECTED, REVIEWED, REVIEWED_PARTIAL, SUPPLIER_REVIEWED ]
                    | **supplierProposalDestinationId** (string) : [optional] The supplier proposal destination identifier.
                    | **supplierProposalExtension** (SupplierProposalExtension) : [optional]
                        | oneOf **amazonMediaExtension** (AmazonMediaExtension) : [required] Amazon Media specific proposal attributes.
                        | oneOf **amazonPublisherCloudExtension** (AmazonPublisherCloudExtension) : [required] Target based on Amazon Publisher Service proposal attributes.
                        | oneOf **amazonPublisherDirectExtension** (AmazonPublisherDirectExtension) : [required] Target based on Amazon Publisher Service proposal attributes.
                    | **supplierProposalId** (string) : [required] The unique identifier for the proposal.
                    | **supplierProposalType** (SupplierProposalType) : [optional] Enum [ AMAZON_MEDIA, AMAZON_PUBLISHER_CLOUD, AMAZON_PUBLISHER_DIRECT ]
                    | **supplierProposedDealIds** (list<string>) : [optional] The proposed deals associated with this proposal. 0..15 items
                    | **version** (int) : [required] The version number of the proposal. int32

            207 MultiStatus: inspect ``error`` and ``success`` in the payload
            to know which items succeeded and which failed.

        Headers
            | **Amazon-Ads-AccountId** (string) : [optional] The identifier of an Amazon Ads Advertiser Account.
            | **Amazon-Ads-ClientId** (string) : [required] The identifier of a client associated with a 'Login with Amazon' account.
            | **Amazon-Ads-Manager-AccountId** (string) : [optional] The identifier of an Amazon Ads Manager Account.

        Requires one of these permissions:
            inventory_edit
        """
        schema_version = 'application/json'
        headers = {"Accept": schema_version, "Content-Type": schema_version}
        account_id = kwargs.pop('account_id', None)
        if account_id:
            headers["Amazon-Ads-AccountId"] = account_id
        return self._request(kwargs.pop('path'), data=Utils.convert_body(kwargs.pop('body'), False), params=kwargs, headers=headers)
