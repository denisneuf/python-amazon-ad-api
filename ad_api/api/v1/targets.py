from ad_api.base import Client, sp_endpoint, ApiResponse, Utils


class Targets(Client):
    r"""
    Targets(account='default', marketplace: Marketplaces = Marketplaces.EU, credentials=None, debug=False)

    Amazon Ads API v1 - unified Targets endpoints

    The v1 API is not split by product: every call goes to the same resource
    (``/adsApi/v1/...``) and the product is selected in the request body via
    ``adProductFilter``.
    """

    @sp_endpoint('/adsApi/v1/query/targets', method='POST', headers=['Amazon-Ads-AccountId', 'Amazon-Advertising-API-Scope'])
    def query_targets(self, **kwargs) -> ApiResponse:
        r"""
        query_targets(body: dict) -> ApiResponse

        Amazon Ads API v1 - Query Targets (operationId: QueryTarget)

        Request Body [Required]
            | **adProductFilter** (dict) : [required]
                | **include** (list<AdProduct>) : Enum [ AMAZON_DSP, SPONSORED_BRANDS, SPONSORED_DISPLAY, SPONSORED_PRODUCTS, SPONSORED_TELEVISION ]
            | **targetIdFilter** (dict) [optional]
                | **include** (list<string>) : Target identifiers
            | **adGroupIdFilter** (dict) [optional]
                | **include** (list<string>) : Ad group identifiers
            | **campaignIdFilter** (dict) [optional]
                | **include** (list<string>) : Campaign identifiers
            | **keywordFilter** (dict) [optional]
                | **include** (list<string>) : Keyword texts
                | **queryTermMatchType** (string) : [required] Enum [ BROAD_MATCH, EXACT_MATCH ]
            | **productIdFilter** (dict) [optional]
                | **include** (list<string>) : Product identifiers
                | **queryTermMatchType** (string) : [required] Enum [ BROAD_MATCH, EXACT_MATCH ]
            | **matchTypeFilter** (dict) [optional]
                | **include** (list<MatchType>) : Enum [ BROAD, EXACT, INTERESTED_AUDIENCE, KEYWORDS_CLOSE_MATCH, KEYWORDS_LOOSE_MATCH, KEYWORDS_RELATED_TO_GIFTS, KEYWORDS_RELATED_TO_PEER_BRANDS_PRODUCT_CATEGORY, KEYWORDS_RELATED_TO_PRIME_DAY, KEYWORDS_RELATED_TO_YOUR_BRAND, KEYWORDS_RELATED_TO_YOUR_LANDING_PAGES, KEYWORDS_RELATED_TO_YOUR_PRODUCT_CATEGORY, PHRASE, PRODUCTS_SIMILAR_TO_ADVERTISED_PRODUCTS, PRODUCT_COMPLEMENTS, PRODUCT_EXACT, PRODUCT_REMARKETING, PRODUCT_SIMILAR, PRODUCT_SUBSTITUTES ]
            | **negativeFilter** (dict) [optional]
                | **include** (list<boolean>) : Keep only negative or non-negative targets
            | **targetTypeFilter** (dict) [optional]
                | **include** (list<TargetType>) : Enum [ AD_EXPOSURE_REMARKETING, AD_INITIATION, AD_PLAYER_SIZE, APP, AUDIENCE, BRAND_SAFETY_CATEGORY, BRAND_SAFETY_TIER, CONTENT_CATEGORY, CONTENT_GENRE, CONTENT_INSTREAM_POSITION, CONTENT_OUTSTREAM_POSITION, CONTENT_RATING, DAYPART, DEVICE, DOMAIN, FOLD_POSITION, INVENTORY_SOURCE, KEYWORD, LOCATION, NATIVE_CONTENT_POSITION, PLACEMENT_TYPE, PRODUCT, PRODUCT_AUDIENCE, PRODUCT_CATEGORY, SKIPPABILITY, THEME, THIRD_PARTY, VIDEO_AD_FORMAT, VIDEO_CONTENT_DURATION ]
            | **nativeLanguageLocaleFilter** (dict) [optional]
                | **include** (list<string>) : Locales of the unlocalized keyword text
            | **retailerIdFilter** (dict) [optional]
                | **include** (list<string>) : Retailer identifiers
            | **stateFilter** (dict) [optional]
                | **include** (list<State>) : Enum [ ARCHIVED, DRAFT, ENABLED, PAUSED ]
            | **marketplaceScopeFilter** (dict) [optional]
                | **include** (list<MarketplaceScope>) : Enum [ GLOBAL, SINGLE_MARKETPLACE ]
            | **retailerScopeFilter** (dict) [optional]
                | **include** (list<RetailerScope>) : Enum [ AMAZON, OTHER_RETAILERS ]
            | **maxResults** (int) [optional] Maximum number of records in the response
            | **nextToken** (string) [optional] Token to navigate to the next page

        Headers
            | **Amazon-Ads-AccountId** (string) [optional] Advertiser account identifier

        Returns
            ApiResponse
                | **targets** (list), **nextToken** (string)

        Returns (200)
            | **totalResults** (int) : [optional] int32

        For ``INTEGRAL_AD_SCIENCE_CONTEXTUAL_AVOIDANCE`` targets, the
        ``integralAdScienceContextualAvoidance`` detail object may include
        optional ``avoidanceVertical`` (list<string>, max 500 items): the
        unique identifier of the IAS contextual vertical avoidance segment,
        alongside ``avoidanceSegments``.

        Headers
            | **Amazon-Ads-ClientId** (string) : [required] The identifier of a client associated with a 'Login with Amazon' account.
            | **Amazon-Advertising-API-Scope** (string) : [optional] The identifier of a profile associated with the advertiser account. Use GET method on Profiles resource to list profiles associated with the access token passed in the HTTP Authorization header and choose profile id profileId from the response to pass it as input.

        Requires one of these permissions:
            advertiser_campaign_edit, dsp_campaign_view, campaign_view,
            advertiser_campaign_view, campaign_edit, dsp_campaign_edit
        """
        schema_version = 'application/json'
        headers = {"Accept": schema_version, "Content-Type": schema_version}

        # Optional account header, taken from kwargs and removed before the
        # call is built: left in kwargs it would travel in the query string.
        account_id = kwargs.pop('account_id', None)
        if account_id:
            headers["Amazon-Ads-AccountId"] = account_id

        return self._request(kwargs.pop('path'), data=Utils.convert_body(kwargs.pop('body'), False), params=kwargs, headers=headers)

    @sp_endpoint('/adsApi/v1/create/targets', method='POST', headers=['Amazon-Ads-AccountId', 'Amazon-Advertising-API-Scope'])
    def create_targets(self, **kwargs) -> ApiResponse:
        r"""
        create_targets(body: dict) -> ApiResponse

        Amazon Ads API v1 - Create Targets (operationId: CreateTarget)

        Request Body [Required]
            | **targets** (list<dict>) : [required] One or more target objects.
              Each object requires **adProduct**, **negative**, **state**,
              **targetDetails** and **targetType**.

        Target fields
            | **adProduct** (string) : [required] Enum [ AMAZON_DSP, SPONSORED_BRANDS, SPONSORED_DISPLAY, SPONSORED_PRODUCTS, SPONSORED_TELEVISION ]
            | **negative** (boolean) : [required] True for a negative target
            | **state** (string) : [required] Enum [ DRAFT, ENABLED, PAUSED ]
            | **targetDetails** (dict) : [required] Exactly one of the variants below
            | **targetType** (string) : [required] Enum [ AD_EXPOSURE_REMARKETING, AD_INITIATION, AD_PLAYER_SIZE, APP, AUDIENCE, BRAND_SAFETY_CATEGORY, BRAND_SAFETY_TIER, CONTENT_CATEGORY, CONTENT_GENRE, CONTENT_INSTREAM_POSITION, CONTENT_OUTSTREAM_POSITION, CONTENT_RATING, DAYPART, DEVICE, DOMAIN, FOLD_POSITION, INVENTORY_SOURCE, KEYWORD, LOCATION, NATIVE_CONTENT_POSITION, PLACEMENT_TYPE, PRODUCT, PRODUCT_AUDIENCE, PRODUCT_CATEGORY, SKIPPABILITY, THEME, THIRD_PARTY, VIDEO_AD_FORMAT, VIDEO_CONTENT_DURATION ]
            | **adGroupId** (string) [optional] Identifier of the parent ad group
            | **campaignId** (string) [optional] Identifier of the parent campaign
            | **bid** (dict) [optional]
                | **bid** (number) : Bid value
                | **marketplaceSettings** (list<dict>) : Per marketplace bids
            | **marketplaceScope** (string) : Enum [ GLOBAL, SINGLE_MARKETPLACE ]
            | **marketplaces** (list<dict>) : Marketplaces where the target runs
            | **marketplaceConfigurations** (list<dict>) : Each with **marketplace** and **overrides** (both required)
            | **tags** (list<dict>) : Each with **key** and **value** (both required)

        targetDetails variants (use exactly one key, matching ``targetType``)
            | **keywordTarget** : requires ``keyword`` + ``matchType`` (Enum BROAD, EXACT, PHRASE);
              optional ``nativeLanguageKeyword``, ``nativeLanguageLocale``
            | **productTarget** : requires ``matchType``, ``product``, ``productIdType``
            | **productCategoryTarget** : requires ``productCategoryRefinement``;
              optional ``matchType``, ``productGenreRefinement``
            | **productAudienceTarget** : requires ``asin``, ``event``, ``lookback``, ``matchType``
            | **audienceTarget** : requires ``audienceId``; optional ``acrossGroupOperator``, ``groupId``, ``inGroupOperator``
            | **locationTarget** : requires ``locationId``; optional ``locationIdResolved``
            | **domainTarget** : requires ``domainTargetDetails``, ``domainTargetType``
            | **appTarget** : requires ``appId``, ``appType``
            | **deviceTarget** : requires ``deviceType``; optional ``deviceOrientation``, ``mobileDevice``, ``mobileEnvironment``, ``mobileOs``
            | **dayPartTarget** : requires ``dayOfWeek``, ``timeOfDay``
            | **contentCategoryTarget** : requires ``contentCategoryId``
            | **contentGenreTarget** : requires ``contentGenre``
            | **contentRatingTarget** : requires ``contentRatingType``, ``contentRatingTypeDetails``
            | **brandSafetyTierTarget** : requires ``brandSafetyTier``
            | **brandSafetyCategoryTarget** : requires ``brandSafetyCategory``
            | **inventorySourceTarget** : requires ``inventorySourceId``, ``inventorySourceType``
            | **adInitiationTarget** : requires ``videoInitiationType``
            | **adPlayerSizeTarget** : requires ``adPlayerSize``
            | **videoAdFormatTarget** : requires ``videoAdFormat``
            | **thirdPartyTarget** : requires ``thirdPartyTargetDetails``, ``thirdPartyTargetType``
            | **themeTarget** : requires ``matchType``
            | **contentInstreamPositionTarget** : requires ``instreamPosition``
            | **contentOutstreamPositionTarget** : requires ``outstreamPosition``
            | **videoContentDurationTarget** : requires ``duration``
            | **foldPositionTarget** : requires ``foldPosition``
            | **nativeContentPositionTarget** : requires ``nativePosition``
            | **placementTypeTarget** : requires ``placementType``
            | **skippabilityTarget** : requires ``skippabilityType``

        Third-party target details (for ``targetType: THIRD_PARTY``):

        ``thirdPartyTargetType`` selects one of 33 providers/segments:

        | **Comscore** (2): COMSCORE_CONTEXTUAL, COMSCORE_CONTEXTUAL_MODELED
        | **DoubleVerify** (7): DOUBLE_VERIFY_AUTHENTIC_ATTENTION, DOUBLE_VERIFY_AUTHENTIC_BRAND_SAFETY,
          DOUBLE_VERIFY_BRAND_SAFETY, DOUBLE_VERIFY_CUSTOM_CONTEXTUAL_SEGMENT_ID,
          DOUBLE_VERIFY_FRAUD_INVALID_TRAFFIC, DOUBLE_VERIFY_STANDARD_DISPLAY_BRAND_SAFETY,
          DOUBLE_VERIFY_VIEWABILITY
        | **Integral Ad Science** (7): INTEGRAL_AD_SCIENCE_BRAND_SAFETY, INTEGRAL_AD_SCIENCE_CONTEXTUAL_AVOIDANCE,
          INTEGRAL_AD_SCIENCE_CONTEXTUAL_TARGETING, INTEGRAL_AD_SCIENCE_FRAUD_INVALID_TRAFFIC,
          INTEGRAL_AD_SCIENCE_QUALITY_SYNC, INTEGRAL_AD_SCIENCE_VIEWABILITY
        | **NewsGuard** (2): NEWS_GUARD_BRAND_GUARD_MISINFORMATION_SAFETY, NEWS_GUARD_BRAND_GUARD_TRUSTED_NEWS_TARGETING
        | **Pixalate** (1): PIXALATE_FRAUD_INVALID_TRAFFIC
        | **Peer39** (9): PEER39_BRAND_SAFETY, PEER39_CUSTOM_CONTEXTUAL, PEER39_INTEREST_TARGETING,
          PEER39_LANGUAGE_CATEGORIES, PEER39_MOBILE_APP_CATEGORIES, PEER39_PAGE_SIGNAL,
          PEER39_SENTIMENT_CATEGORIES, PEER39_SOCIAL_PREDICTS, PEER39_STANDARD_CONTEXTUAL
        | **Adelaide** (2): ADELAIDE_AU_MEDIA_QUALITY, ADELAIDE_AU_QUALITY_FLOOR
        | **Barometer** (2): BAROMETER_GENRES, BAROMETER_RISK_CATEGORIES

        Each type requires its corresponding detail object in ``thirdPartyTargetDetails``
        (e.g., ``doubleVerifyBrandSafety``, ``integralAdScienceViewability``,
        ``comscoreContextual``, ``peer39BrandSafety``, ``adelaideAuMediaQuality``,
        ``barometerGenres``, etc.).

        For ``INTEGRAL_AD_SCIENCE_CONTEXTUAL_AVOIDANCE``, the
        ``integralAdScienceContextualAvoidance`` detail object may include
        optional ``avoidanceVertical`` (list<string>, max 500 items): the
        unique identifier of the IAS contextual vertical avoidance segment,
        alongside ``avoidanceSegments``.

        Example of the envelope::

            {"targetDetails": {"keywordTarget": {"keyword": "running shoes", "matchType": "EXACT"}}}

        Headers
            | **Amazon-Ads-AccountId** (string) [optional] Advertiser account identifier

        Returns
            ApiResponse
                | **207** MultiStatus response with partial errors. Inspect the payload
                  to know which targets were created and which failed.

        Returns (207)
            | **partialSuccess** (list<TargetPartialIndex>) : [optional] 0..1000 items
            | **success** (list<TargetMultiStatusSuccess>) : [optional] 0..1000 items

        Headers
            | **Amazon-Ads-ClientId** (string) : [required] The identifier of a client associated with a 'Login with Amazon' account.
            | **Amazon-Advertising-API-Scope** (string) : [optional] The identifier of a profile associated with the advertiser account. Use GET method on Profiles resource to list profiles associated with the access token passed in the HTTP Authorization header and choose profile id profileId from the response to pass it as input.

        Requires one of these permissions:
            advertiser_campaign_edit, campaign_edit, dsp_campaign_edit
        """
        schema_version = 'application/json'
        headers = {"Accept": schema_version, "Content-Type": schema_version}

        # Optional account header, taken from kwargs and removed before the
        # call is built: left in kwargs it would travel in the query string.
        account_id = kwargs.pop('account_id', None)
        if account_id:
            headers["Amazon-Ads-AccountId"] = account_id

        return self._request(kwargs.pop('path'), data=Utils.convert_body(kwargs.pop('body'), False), params=kwargs, headers=headers)

    @sp_endpoint('/adsApi/v1/update/targets', method='POST', headers=['Amazon-Ads-AccountId', 'Amazon-Advertising-API-Scope'])
    def update_targets(self, **kwargs) -> ApiResponse:
        r"""
        update_targets(body: dict) -> ApiResponse

        Amazon Ads API v1 - Update Targets (operationId: UpdateTarget)

        Request Body [Required]
            | **targets** (list<dict>) : [required] One or more target objects.
              Each object requires **targetId** and may include any of the fields below.

        Target fields [optional except targetId]
            | **targetId** (string) : [required] The identifier of the target to update.
            | **state** (string) : Enum [ DRAFT, ENABLED, PAUSED ]
            | **bid** (dict) : ``bid`` (number) and ``marketplaceSettings``
            | **campaignId** (string)
            | **marketplaceScope** (string) : Enum [ GLOBAL, SINGLE_MARKETPLACE ]
            | **marketplaces** (list<dict>)
            | **marketplaceConfigurations** (list<dict>)
            | **tags** (list<dict>)

            Note: ``targetDetails``, ``targetType``, ``negative`` and ``adProduct``
            are not part of the update body. To change what a target points at,
            delete it and create a new one.

        Headers
            | **Amazon-Ads-AccountId** (string) [optional] Advertiser account identifier

        Returns
            ApiResponse
                | **207** MultiStatus response with partial errors. Inspect the payload
                  to know which targets were updated and which failed.

        Returns (207)
            | **partialSuccess** (list<TargetPartialIndex>) : [optional] 0..1000 items
            | **success** (list<TargetMultiStatusSuccess>) : [optional] 0..1000 items

        Headers
            | **Amazon-Ads-ClientId** (string) : [required] The identifier of a client associated with a 'Login with Amazon' account.
            | **Amazon-Advertising-API-Scope** (string) : [optional] The identifier of a profile associated with the advertiser account. Use GET method on Profiles resource to list profiles associated with the access token passed in the HTTP Authorization header and choose profile id profileId from the response to pass it as input.

        Requires one of these permissions:
            advertiser_campaign_edit, campaign_edit, dsp_campaign_edit
        """
        schema_version = 'application/json'
        headers = {"Accept": schema_version, "Content-Type": schema_version}

        # Optional account header, taken from kwargs and removed before the
        # call is built: left in kwargs it would travel in the query string.
        account_id = kwargs.pop('account_id', None)
        if account_id:
            headers["Amazon-Ads-AccountId"] = account_id

        return self._request(kwargs.pop('path'), data=Utils.convert_body(kwargs.pop('body'), False), params=kwargs, headers=headers)

    @sp_endpoint('/adsApi/v1/delete/targets', method='POST', headers=['Amazon-Ads-AccountId', 'Amazon-Advertising-API-Scope'])
    def delete_targets(self, **kwargs) -> ApiResponse:
        r"""
        delete_targets(body: dict) -> ApiResponse

        Amazon Ads API v1 - Delete Targets (operationId: DeleteTarget)

        Request Body [Required]
            Schema: ``DeleteTargetRequest``.
            | **targetIds** (list<string>) : [required] Target identifiers to delete.
            |   Min 1, max 1000 items per request.

        Permissions
            Requires one of: ``advertiser_campaign_edit``, ``campaign_edit``, ``dsp_campaign_edit``.

        Headers
            | **Amazon-Ads-AccountId** (string) [optional] Advertiser account identifier
            | **Amazon-Advertising-API-ClientId** (string) [required] Client ID
            | **Amazon-Advertising-API-Scope** (string) [optional] Profile scope

        Returns
            ApiResponse
                | **207** MultiStatus. Response schema: ``TargetMultiStatusResponseWithPartialErrors``.
                |   **success** (list): Array of successfully deleted targets.
                |     Each: ``targetId`` (str), ``index`` (int).
                |   **partialSuccess** (list): Partially successful deletions (if any).
                |   **error** (list): Failed deletions with error details.
                |     Each: ``index`` (int), ``errorCode`` (str), ``errorMessage`` (str), ``targetId`` (str).

        Errors
            400: Invalid request (e.g., targetIds empty or > 1000).
            401: Unauthorized.
            403: Forbidden (missing permissions).
            404: Not found.
            413: Payload too large (batch size limit exceeded for ad product).
            429: Rate limited.
            5xx: Server errors.

        Note
            Batch size limits are specific to each ad product (SP, SB, SD, DSP, STV).
            Refer to ad-product-specific documentation for applicable limits.

        Headers
            | **Amazon-Ads-ClientId** (string) : [required] The identifier of a client associated with a 'Login with Amazon' account.
        """
        schema_version = 'application/json'
        headers = {"Accept": schema_version, "Content-Type": schema_version}

        # Optional account header, taken from kwargs and removed before the
        # call is built: left in kwargs it would travel in the query string.
        account_id = kwargs.pop('account_id', None)
        if account_id:
            headers["Amazon-Ads-AccountId"] = account_id

        return self._request(kwargs.pop('path'), data=Utils.convert_body(kwargs.pop('body'), False), params=kwargs, headers=headers)
