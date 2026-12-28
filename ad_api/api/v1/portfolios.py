from ad_api.base import Client, sp_endpoint, ApiResponse, Utils


class Portfolios(Client):
    r"""
    Portfolios(account='default', marketplace: Marketplaces = Marketplaces.EU, credentials=None, debug=False)

    Amazon Ads API v1 - unified Portfolios endpoints

    A portfolio groups campaigns under one name, one budget and one set of
    marketplace rules. It is the v1 replacement for the v2 ``/v2/portfolios``
    routes, retired in March 2025, and for the v3 ``/portfolios`` family.

    Three routes, all POST. There is no GET on a path and no DELETE:

        /adsApi/v1/create/portfolios   CreatePortfolio
        /adsApi/v1/query/portfolios    QueryPortfolio
        /adsApi/v1/update/portfolios   UpdatePortfolio

    A portfolio is never deleted: it is retired by updating ``state`` to
    ARCHIVED, which is a terminal state and cannot be reverted.

    Budget sharing is the new part
    ------------------------------
    ``budgetControls.campaignBudgetSharing.shareUnspentCampaignBudget``
    (ENABLED or DISABLED) lets the campaigns of the portfolio spend budget
    that the other campaigns did not use, instead of each campaign being
    capped on its own.

    Global and per marketplace
    --------------------------
    A portfolio is GLOBAL, covering every marketplace named in
    ``marketplaces``, or SINGLE_MARKETPLACE. When it is global,
    ``marketplaceConfigurations`` overrides ``budgetControls``,
    ``startDateTime``, ``endDateTime`` and ``state`` for one marketplace, up
    to 30 overrides. Anything not overridden carries the global value.

    Writes answer 207, not 200: a batch can create some portfolios and
    reject others, so ``success`` and ``error`` in the payload have to be read
    together, indexed the same way.
    """

    @sp_endpoint('/adsApi/v1/create/portfolios', method='POST', headers=['Amazon-Ads-AccountId', 'Amazon-Advertising-API-Scope'])
    def create_portfolios(self, **kwargs) -> ApiResponse:
        r"""
        create_portfolios(body: dict) -> ApiResponse

        Amazon Ads API v1 - Create Portfolios (operationId: CreatePortfolio)

        Request Body [Required]
            | **portfolios** (list<PortfolioCreate>) : [required] 1..100

        PortfolioCreate fields
            | **name** (string) : the name of the portfolio
            | **state** (string) : Enum [ DRAFT, ENABLED, PAUSED, PROPOSED ]
            | **marketplaceScope** (string) : Enum [ GLOBAL, SINGLE_MARKETPLACE ]
            | **marketplaces** (list<Marketplace>) : 0..30 country codes
            | **budget** (dict)
                | **budgetType** (string) : [required] MONETARY
                | **budgetValue** (dict) : [required] the monetary value
                | **recurrenceTimePeriod** (string) : [required]
                  Enum [ DAILY, LIFETIME ]
            | **budgetControls** (dict)
                | **campaignBudgetSharing** (dict) : [required]
                    | **shareUnspentCampaignBudget** (string) : [required]
                      Enum [ DISABLED, ENABLED ]
            | **marketplaceConfigurations** (list<dict>) : 0..30
                | **marketplace** (string) : [required] the country code
                | **overrides** (dict) : [required]
                    | **budgetControls**, **startDateTime**,
                      **endDateTime**, **state**
            | **startDateTime** (string) : ISO 8601, with a LIFETIME budget
            | **endDateTime** (string) : ISO 8601, with a LIFETIME budget

        Returns
            207 MultiStatus with success[] and error[] indexed together.
            Each success carries the created Portfolio and its position.

        This writes into the account. A 207 is not all or nothing: read both
        lists before assuming every portfolio was created.

        Headers
            | **Amazon-Ads-AccountId** (string) : [optional] The identifier of an Amazon Ads Advertiser Account.
            | **Amazon-Ads-ClientId** (string) : [required] The identifier of a client associated with a 'Login with Amazon' account.
            | **Amazon-Advertising-API-Scope** (string) : [optional] The identifier of a profile associated with the advertiser account. Use GET method on Profiles resource to list profiles associated with the access token passed in the HTTP Authorization header and choose profile id profileId from the response to pass it as input.

        Requires one of these permissions:
            advertiser_campaign_edit
        """
        schema_version = 'application/json'
        headers = {"Accept": schema_version, "Content-Type": schema_version}
        # The contract marks this body required: omit it and the call raises
        # KeyError here rather than reaching the service.
        body = kwargs.pop('body')

        # Optional account header, taken from kwargs and removed before the
        # call is built: left in kwargs it would travel in the query string.
        account_id = kwargs.pop('account_id', None)
        if account_id:
            headers['Amazon-Ads-AccountId'] = account_id

        return self._request(kwargs.pop('path'), data=Utils.convert_body(body, False),
                             params=kwargs, headers=headers)

    @sp_endpoint('/adsApi/v1/query/portfolios', method='POST', headers=['Amazon-Ads-AccountId', 'Amazon-Advertising-API-Scope'])
    def query_portfolios(self, **kwargs) -> ApiResponse:
        r"""
        query_portfolios(body: dict) -> ApiResponse

        Amazon Ads API v1 - Query Portfolios (operationId: QueryPortfolio)

        A POST that reads: the filters travel in the body, not in the path.

        Request Body
            | **portfolioIdFilter** (dict) [optional]
                | **include** (list<string>) : 1..1000 portfolio identifiers
            | **nameFilter** (dict) [optional]
                | **include** (list<string>) : 1..100 names
                | **queryTermMatchType** (string) : [required]
                  Enum [ BROAD_MATCH, EXACT_MATCH ]
            | **stateFilter** (dict) [optional]
                | **include** (list<State>) : ARCHIVED, DRAFT, ENABLED,
                  PAUSED, PROPOSED
            | **marketplaceScopeFilter** (dict) [optional]
                | **include** (list<MarketplaceScope>) : exactly 1,
                  GLOBAL or SINGLE_MARKETPLACE
            | **maxResults** (int) : 1..100, default 100
            | **nextToken** (string) : the token from the previous page

        Returns
            | **portfolios** (list<Portfolio>), **nextToken** (string)

        Portfolio fields
            | **portfolioId**, **globalPortfolioId**, **name**, **state**,
              **status**
            | **budget**, **budgetControls**
            | **startDateTime**, **endDateTime**
            | **marketplaces** (list<string>), **marketplaceScope**
            | **marketplaceConfigurations** (list<dict>) : the per marketplace
              overrides, 0..30

        Headers
            | **Amazon-Ads-AccountId** (string) : [optional] The identifier of an Amazon Ads Advertiser Account.
            | **Amazon-Ads-ClientId** (string) : [required] The identifier of a client associated with a 'Login with Amazon' account.
            | **Amazon-Advertising-API-Scope** (string) : [optional] The identifier of a profile associated with the advertiser account. Use GET method on Profiles resource to list profiles associated with the access token passed in the HTTP Authorization header and choose profile id profileId from the response to pass it as input.

        Requires one of these permissions:
            advertiser_campaign_edit, advertiser_campaign_view
        """
        schema_version = 'application/json'
        headers = {"Accept": schema_version, "Content-Type": schema_version}
        body = kwargs.pop('body', None)
        # The contract marks the whole request body optional: no `required: true`
        # on the requestBody, and no required member in QueryPortfolioRequest.
        # The service disagrees. Omitting the body answers 400
        # "Invalid JSON: input is empty"; sending `{}` answers 200 with the
        # default page. Measured 2026-11-22. So an empty
        # body is sent when the caller passes none, and the caller's body is
        # sent as-is otherwise.
        data = Utils.convert_body(body if body is not None else {}, False)

        # Both account headers are optional in the contract:
        #   AccountIdHeaderOptional   -> Amazon-Ads-AccountId
        #   ScopeHeaderOptional       -> Amazon-Advertising-API-Scope (the client
        #                                already sends it from the profile_id)
        # Taken from kwargs and removed before the query is built: left in kwargs
        # they would travel in the query string.
        account_id = kwargs.pop('account_id', None)
        if account_id:
            headers['Amazon-Ads-AccountId'] = account_id

        return self._request(kwargs.pop('path'), data=data, params=kwargs, headers=headers)

    @sp_endpoint('/adsApi/v1/update/portfolios', method='POST', headers=['Amazon-Ads-AccountId', 'Amazon-Advertising-API-Scope'])
    def update_portfolios(self, **kwargs) -> ApiResponse:
        r"""
        update_portfolios(body: dict) -> ApiResponse

        Amazon Ads API v1 - Update Portfolios (operationId: UpdatePortfolio)

        Request Body [Required]
            | **portfolios** (list<PortfolioUpdate>) : [required] 1..100

        PortfolioUpdate fields
            | **portfolioId** (string) : [required] the portfolio to rewrite
            | **name** (string)
            | **state** (string) : Enum [ DRAFT, ENABLED, PAUSED, PROPOSED,
              ARCHIVED ]
            | **budget** (dict)
                | **budgetType**, **budgetValue** (UpdateBudgetValue),
                  **recurrenceTimePeriod**
            | **budgetControls** (dict)
                | **campaignBudgetSharing** (dict)
                    | **shareUnspentCampaignBudget** (string) : ENABLED, DISABLED
            | **marketplaces** (list<Marketplace>) : 0..30
            | **marketplaceConfigurations** (list<dict>) : 0..30
            | **startDateTime** (string) : nullable
            | **endDateTime** (string) : nullable

        Returns
            207 MultiStatus with success[] and error[] indexed together.

        ARCHIVED is terminal: a portfolio set to ARCHIVED cannot be
        reactivated. With no delete route, archiving is how a portfolio is
        retired.

        Headers
            | **Amazon-Ads-AccountId** (string) : [optional] The identifier of an Amazon Ads Advertiser Account.
            | **Amazon-Ads-ClientId** (string) : [required] The identifier of a client associated with a 'Login with Amazon' account.
            | **Amazon-Advertising-API-Scope** (string) : [optional] The identifier of a profile associated with the advertiser account. Use GET method on Profiles resource to list profiles associated with the access token passed in the HTTP Authorization header and choose profile id profileId from the response to pass it as input.

        Requires one of these permissions:
            advertiser_campaign_edit
        """
        schema_version = 'application/json'
        headers = {"Accept": schema_version, "Content-Type": schema_version}
        # The contract marks this body required: omit it and the call raises
        # KeyError here rather than reaching the service.
        body = kwargs.pop('body')

        # Optional account header, taken from kwargs and removed before the
        # call is built: left in kwargs it would travel in the query string.
        account_id = kwargs.pop('account_id', None)
        if account_id:
            headers['Amazon-Ads-AccountId'] = account_id

        return self._request(kwargs.pop('path'), data=Utils.convert_body(body, False),
                             params=kwargs, headers=headers)
