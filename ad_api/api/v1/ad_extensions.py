from ad_api.base import Client, sp_endpoint, ApiResponse, Utils


class AdExtensions(Client):
    r"""
    AdExtensions(account='default', marketplace: Marketplaces = Marketplaces.EU, credentials=None, debug=False)

    Amazon Ads API v1 - unified AdExtensions endpoints

    An ad extension adds delivery detail to an existing Sponsored Products ad
    rather than creating a new one. The contract declares exactly two types:

    - ``PROMPTS`` -- a prompt-style text extension.
    - ``VIDEO`` -- a video extension.

    There is no delete route. An extension is created, queried and updated; the
    only thing ``update`` changes is ``state``, so ending one means pausing or
    archiving it. Editing its content means creating a new extension and
    archiving the old one.

    Like every v1 resource, the product is chosen in the body through
    ``adProductFilter`` / ``adProduct``, never in the path. For this contract
    the enum is a single value, ``SPONSORED_PRODUCTS``.
    """

    @sp_endpoint('/adsApi/v1/query/adExtensions', method='POST', headers=['Amazon-Ads-AccountId', 'Amazon-Advertising-API-Scope'])
    def query_ad_extensions(self, **kwargs) -> ApiResponse:
        r"""
        query_ad_extensions(body: dict) -> ApiResponse

        Amazon Ads API v1 - Query AdExtensions (operationId: SPQueryAdExtension)

        Request Body
            | **adProductFilter** (dict) [optional here, required by the service in practice]
                | **include** (list<AdProduct>) : Enum [ SPONSORED_PRODUCTS ]
            | **adIdFilter** (dict) [optional]
                | **include** (list<string>) : 1..300 ad identifiers
            | **adGroupIdFilter** (dict) [optional]
                | **include** (list<string>) : ad group identifiers
            | **adExtensionIdFilter** (dict) [optional]
                | **include** (list<string>) : extension identifiers
            | **adExtensionStatusFilter** (dict) [optional]
                | **include** (list<AdExtensionStatus>)
            | **adExtensionTypeFilter** (dict) [optional]
                | **include** (list<AdExtensionType>) : Enum [ PROMPTS, VIDEO ], exactly one value
            | **stateFilter** (dict) [optional]
                | **include** (list<State>) : Enum [ ENABLED, PAUSED, ARCHIVED ], 1..3 values
            | **maxResults** (int) [optional] Maximum number of records in the response
            | **nextToken** (string) [optional] Token to navigate to the next page

        Every filter object is shaped ``{"include": [...]}``, and ``include`` is
        required inside each one. An empty ``{}`` body is not the same as no
        filter: send the body you mean.

        Headers
            | **Amazon-Ads-AccountId** (string) [optional] Advertiser account identifier

        Returns
            ApiResponse

        Returns (200)
            | **adExtensions** (list<AdExtension>) : [optional] 0..1000 items

        Headers
            | **Amazon-Ads-ClientId** (string) : [required] The identifier of a client associated with a 'Login with Amazon' account.
            | **Amazon-Advertising-API-Scope** (string) : [optional] The identifier of a profile associated with the advertiser account. Use GET method on Profiles resource to list profiles associated with the access token passed in the HTTP Authorization header and choose profile id profileId from the response to pass it as input.

        Requires one of these permissions:
            advertiser_campaign_edit, advertiser_campaign_view
        """
        schema_version = 'application/json'
        headers = {"Accept": schema_version, "Content-Type": schema_version}

        # Optional account header, taken from kwargs and removed before the
        # call is built: left in kwargs it would travel in the query string.
        account_id = kwargs.pop('account_id', None)
        if account_id:
            headers["Amazon-Ads-AccountId"] = account_id

        return self._request(kwargs.pop('path'), data=Utils.convert_body(kwargs.pop('body'), False), params=kwargs, headers=headers)

    @sp_endpoint('/adsApi/v1/create/adExtensions', method='POST', headers=['Amazon-Ads-AccountId', 'Amazon-Advertising-API-Scope'])
    def create_ad_extensions(self, **kwargs) -> ApiResponse:
        r"""
        create_ad_extensions(body: dict) -> ApiResponse

        Amazon Ads API v1 - Create AdExtensions (operationId: SPCreateAdExtension)

        Request Body [Required]
            | **adExtensions** (list, 1..50) [required]

              Each element:
                | **adExtensionSettings** (SPCreateAdExtensionSettings) [required]
                | **adExtensionType** (string) [required] Enum [ PROMPTS, VIDEO ]
                | **adProduct** (string) [required] Enum [ SPONSORED_PRODUCTS ]
                | **marketplaceScope** (string) [required] Enum [ SINGLE_MARKETPLACE ]
                | **marketplaces** (list<string>) [required] marketplaces the extension applies to
                | **state** (string) [required] Enum [ ENABLED, PAUSED ]
                | **adExtensionStatus** (SPAdExtensionStatus) [optional]
                | **adGroupId** (string) [optional] ad group the extension belongs to
                | **adId** (string) [optional] ad the extension belongs to

        Headers
            | **Amazon-Ads-AccountId** (string) [optional] Advertiser account identifier

        Returns
            ApiResponse

        Returns (207)
            | **error** (list<ErrorsIndex>) : [optional] 0..50 items
            | **partialSuccess** (list<AdExtensionPartialIndex>) : [optional] 0..50 items
            | **success** (list<AdExtensionMultiStatusSuccess>) : [optional] 0..50 items

        Headers
            | **Amazon-Ads-ClientId** (string) : [required] The identifier of a client associated with a 'Login with Amazon' account.
            | **Amazon-Advertising-API-Scope** (string) : [optional] The identifier of a profile associated with the advertiser account. Use GET method on Profiles resource to list profiles associated with the access token passed in the HTTP Authorization header and choose profile id profileId from the response to pass it as input.

        Requires one of these permissions:
            advertiser_campaign_edit
        """
        schema_version = 'application/json'
        headers = {"Accept": schema_version, "Content-Type": schema_version}

        # Optional headers, taken from kwargs and removed before the call is
        # built: left in kwargs they would travel in the query string.
        account_id = kwargs.pop('account_id', None)
        if account_id:
            headers["Amazon-Ads-AccountId"] = account_id

        return self._request(kwargs.pop('path'), data=Utils.convert_body(kwargs.pop('body'), False), params=kwargs, headers=headers)

    @sp_endpoint('/adsApi/v1/update/adExtensions', method='POST', headers=['Amazon-Ads-AccountId', 'Amazon-Advertising-API-Scope'])
    def update_ad_extensions(self, **kwargs) -> ApiResponse:
        r"""
        update_ad_extensions(body: dict) -> ApiResponse

        Amazon Ads API v1 - Update AdExtensions (operationId: SPUpdateAdExtension)

        The contract now accepts ``adExtensionSettings`` for content updates
        (via ``UpdateAdExtensionSettings`` with ``UpdatePromptExtension`` or
        ``UpdateVideoExtension``), plus ``state`` for enable/pause/archive.

        Request Body [Required]
            | **adExtensions** (list, 1..50) [required]

              Each element:
                | **adExtensionId** (string) [required] extension to update
                | **adExtensionSettings** (UpdateAdExtensionSettings) [optional]
                    | **promptExtension** (UpdatePromptExtension) : for PROMPTS type
                    | **videoExtension** (UpdateVideoExtension) : for VIDEO type
                | **state** (string) [optional] Enum [ ENABLED, PAUSED, ARCHIVED ]
                | **marketplaces** (list<string>) [optional] marketplaces the extension applies to

        Headers
            | **Amazon-Ads-AccountId** (string) [optional] Advertiser account identifier

        Returns
            ApiResponse

        Returns (207)
            | **error** (list<ErrorsIndex>) : [optional] 0..50 items
            | **partialSuccess** (list<AdExtensionPartialIndex>) : [optional] 0..50 items
            | **success** (list<AdExtensionMultiStatusSuccess>) : [optional] 0..50 items

        Headers
            | **Amazon-Ads-ClientId** (string) : [required] The identifier of a client associated with a 'Login with Amazon' account.
            | **Amazon-Advertising-API-Scope** (string) : [optional] The identifier of a profile associated with the advertiser account. Use GET method on Profiles resource to list profiles associated with the access token passed in the HTTP Authorization header and choose profile id profileId from the response to pass it as input.

        Requires one of these permissions:
            advertiser_campaign_edit
        """
        schema_version = 'application/json'
        headers = {"Accept": schema_version, "Content-Type": schema_version}

        # Optional headers, taken from kwargs and removed before the call is
        # built: left in kwargs they would travel in the query string.
        account_id = kwargs.pop('account_id', None)
        if account_id:
            headers["Amazon-Ads-AccountId"] = account_id

        return self._request(kwargs.pop('path'), data=Utils.convert_body(kwargs.pop('body'), False), params=kwargs, headers=headers)
