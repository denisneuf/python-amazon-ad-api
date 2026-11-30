from ad_api.base import Client, sp_endpoint, ApiResponse, Utils


_HEADERS = {'Accept': 'application/json'}


class RasCampaignManagement(Client):
    r"""Retail Ad Service - Campaign management - /ras/v1"""

    # ------------------------------------------------------------------
    # Campaigns
    # ------------------------------------------------------------------

    @sp_endpoint('/ras/v1/campaigns/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope'])
    def list_campaigns(self, **kwargs) -> ApiResponse:
        r"""
        list_campaigns(body: (dict, str) = None) -> ApiResponse

        Lists campaigns of Retail Ad Service. Read only.

        Requires one of these permissions: ["advertiser_campaign_edit","advertiser_campaign_view"]

        Kwargs:

        **body**: *dict or str* (data) [optional]
            | {
            |   "campaignIdFilter": {"include": ["string"]},
            |   "nameFilter": {"include": ["string"], "queryTermMatchType": "BROAD_MATCH"},
            |   "portfolioIdFilter": {"include": ["string"]},
            |   "stateFilter": {"include": ["ENABLED"]},
            |   "maxResults": 1000,
            |   "nextToken": "string"
            | }

            No member is required. campaignIdFilter holds up to 1000 ids;
            portfolioIdFilter, nameFilter and the state list up to 100 (states:
            ARCHIVED, ENABLED, PAUSED). maxResults is 1..1000, default 1000.

        Returns ApiResponse

            | **campaigns**: *list* 0..1000, each with campaignId, name, state,
            |     targetingType, budget {budget, budgetType, effectiveBudget},
            |     dynamicBidding, startDate, endDate, portfolioId, tags
            | **nextToken**: *string*
            | **totalResults**: *integer*
        """
        body = kwargs.pop('body', None)
        return self._request(kwargs.pop('path'), params=kwargs, headers=_HEADERS,
                             **({'data': Utils.convert_body(body, False)} if body is not None else {}))

    @sp_endpoint('/ras/v1/campaigns', method='POST',
                 headers=['Amazon-Advertising-API-Scope'])
    def create_campaigns(self, **kwargs) -> ApiResponse:
        r"""
        create_campaigns(body: (dict, str)) -> ApiResponse

        Creates up to 1000 campaigns. This changes the account.

        Requires one of these permissions: ["advertiser_campaign_edit"]

        Kwargs:

        **Prefer**: *string* (header) [optional] 0 responde 207 directo

        **body**: *dict or str* (data) REQUIRED
            | { "campaigns": [ CampaignInput ] }
            |
            | CampaignInput {
            |   "name": "string"                       [required]
            |   "state": "ENABLED"                     [required] ARCHIVED, ENABLED, PAUSED
            |   "targetingType": "AUTO"                [required] AUTO, MANUAL
            |   "budget": {"budget": 10, "budgetType": "DAILY"}   [required]
            |   "dynamicBidding": {                    [required]
            |       "strategy": "MANUAL",
            |       "placementBidding": [{"placement": "PLACEMENT_TOP", "percentage": 10}]
            |   },
            |   "startDate": "YYYYMMDD",
            |   "endDate": "YYYYMMDD",
            |   "portfolioId": "string",
            |   "tags": [{"key": "string", "value": "string"}]
            | }

            Placements: PLACEMENT_BROWSE_OTHER, PLACEMENT_PRODUCT_PAGE,
            PLACEMENT_REST_OF_SEARCH, PLACEMENT_TOP, PLACEMENT_TOP_BROWSE.

        Returns ApiResponse

            207 MultiStatus: **success** and **error** lists, one entry per
            campaign with its index. Inspect both before reporting success.
        """
        body = kwargs.pop('body')
        return self._request(kwargs.pop('path'), params=kwargs, headers=_HEADERS,
                             data=Utils.convert_body(body, False))

    @sp_endpoint('/ras/v1/campaigns', method='PUT',
                 headers=['Amazon-Advertising-API-Scope'])
    def update_campaigns(self, **kwargs) -> ApiResponse:
        r"""
        update_campaigns(body: (dict, str)) -> ApiResponse

        Updates up to 1000 campaigns. This changes the account.

        Requires one of these permissions: ["advertiser_campaign_edit"]

        Kwargs:

        **Prefer**: *string* (header) [optional]

        **body**: *dict or str* (data) REQUIRED
            | { "campaigns": [ CampaignUpdate ] }
            |
            | CampaignUpdate {
            |   "campaignId": "string"                 [required]
            |   "name", "state", "startDate", "endDate", "portfolioId",
            |   "budget": {"budget": 10, "budgetType": "DAILY"},
            |   "dynamicBidding": {"strategy": "MANUAL", "placementBidding": [...]},
            |   "tags": [{"key": "string", "value": "string"}]
            | }

            Only campaignId is required; the rest is the patch.

        Returns ApiResponse
            207 MultiStatus with **success** and **error** lists.
        """
        body = kwargs.pop('body')
        return self._request(kwargs.pop('path'), params=kwargs, headers=_HEADERS,
                             data=Utils.convert_body(body, False))

    @sp_endpoint('/ras/v1/campaigns/delete', method='POST',
                 headers=['Amazon-Advertising-API-Scope'])
    def delete_campaigns(self, **kwargs) -> ApiResponse:
        r"""
        delete_campaigns(body: (dict, str)) -> ApiResponse

        Deletes campaigns. This changes the account.

        Requires one of these permissions: ["advertiser_campaign_edit"]

        Kwargs:

        **body**: *dict or str* (data) REQUIRED
            | { "campaignIdFilter": {"include": ["string"]} }    [required]

            include holds up to 1000 campaign ids.

        Returns ApiResponse
            207 MultiStatus with **success** and **error** lists.
        """
        body = kwargs.pop('body')
        return self._request(kwargs.pop('path'), params=kwargs, headers=_HEADERS,
                             data=Utils.convert_body(body, False))

    # ------------------------------------------------------------------
    # Ad groups
    # ------------------------------------------------------------------

    @sp_endpoint('/ras/v1/adGroups/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope'])
    def list_ad_groups(self, **kwargs) -> ApiResponse:
        r"""
        list_ad_groups(body: (dict, str) = None) -> ApiResponse

        Lists ad groups of Retail Ad Service. Read only.

        Requires one of these permissions: ["advertiser_campaign_edit","advertiser_campaign_view"]

        Kwargs:

        **body**: *dict or str* (data) [optional]
            | {
            |   "adGroupIdFilter": {"include": ["string"]},
            |   "campaignIdFilter": {"include": ["string"]},
            |   "nameFilter": {"include": ["string"], "queryTermMatchType": "BROAD_MATCH"},
            |   "stateFilter": {"include": ["ENABLED"]},
            |   "maxResults": 1000,
            |   "nextToken": "string"
            | }

        Returns ApiResponse

            | **adGroups**: *list* 0..1000, each with adGroupId, campaignId,
            |     name, state, defaultBid, retailerId
            | **nextToken**, **totalResults**
        """
        body = kwargs.pop('body', None)
        return self._request(kwargs.pop('path'), params=kwargs, headers=_HEADERS,
                             **({'data': Utils.convert_body(body, False)} if body is not None else {}))

    @sp_endpoint('/ras/v1/adGroups', method='POST',
                 headers=['Amazon-Advertising-API-Scope'])
    def create_ad_groups(self, **kwargs) -> ApiResponse:
        r"""
        create_ad_groups(body: (dict, str)) -> ApiResponse

        Creates up to 1000 ad groups. This changes the account.

        Requires one of these permissions: ["advertiser_campaign_edit"]

        Kwargs:

        **Prefer**: *string* (header) [optional]

        **body**: *dict or str* (data) REQUIRED
            | { "adGroups": [ AdGroupInput ] }
            |
            | AdGroupInput {
            |   "campaignId": "string"   [required]
            |   "name": "string"         [required]
            |   "retailerId": "string"   [required]
            |   "defaultBid": 1.0        [required]
            |   "state": "ENABLED"       [required] ARCHIVED, ENABLED, PAUSED
            | }

        Returns ApiResponse
            207 MultiStatus with **success** and **error** lists.
        """
        body = kwargs.pop('body')
        return self._request(kwargs.pop('path'), params=kwargs, headers=_HEADERS,
                             data=Utils.convert_body(body, False))

    @sp_endpoint('/ras/v1/adGroups', method='PUT',
                 headers=['Amazon-Advertising-API-Scope'])
    def update_ad_groups(self, **kwargs) -> ApiResponse:
        r"""
        update_ad_groups(body: (dict, str)) -> ApiResponse

        Updates up to 1000 ad groups. This changes the account.

        Requires one of these permissions: ["advertiser_campaign_edit"]

        Kwargs:

        **Prefer**: *string* (header) [optional]

        **body**: *dict or str* (data) REQUIRED
            | { "adGroups": [ AdGroupUpdate ] }
            |
            | AdGroupUpdate {
            |   "adGroupId": "string"   [required]
            |   "name", "state", "defaultBid"
            | }

        Returns ApiResponse
            207 MultiStatus with **success** and **error** lists.
        """
        body = kwargs.pop('body')
        return self._request(kwargs.pop('path'), params=kwargs, headers=_HEADERS,
                             data=Utils.convert_body(body, False))

    @sp_endpoint('/ras/v1/adGroups/delete', method='POST',
                 headers=['Amazon-Advertising-API-Scope'])
    def delete_ad_groups(self, **kwargs) -> ApiResponse:
        r"""
        delete_ad_groups(body: (dict, str)) -> ApiResponse

        Deletes ad groups. This changes the account.

        Requires one of these permissions: ["advertiser_campaign_edit"]

        Kwargs:

        **body**: *dict or str* (data) REQUIRED
            | { "adGroupIdFilter": {"include": ["string"]} }    [required]

        Returns ApiResponse
            207 MultiStatus with **success** and **error** lists.
        """
        body = kwargs.pop('body')
        return self._request(kwargs.pop('path'), params=kwargs, headers=_HEADERS,
                             data=Utils.convert_body(body, False))

    # ------------------------------------------------------------------
    # Product ads
    # ------------------------------------------------------------------

    @sp_endpoint('/ras/v1/productAds/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope'])
    def list_product_ads(self, **kwargs) -> ApiResponse:
        r"""
        list_product_ads(body: (dict, str) = None) -> ApiResponse

        Lists product ads of Retail Ad Service. Read only.

        Requires one of these permissions: ["advertiser_campaign_edit","advertiser_campaign_view"]

        Kwargs:

        **body**: *dict or str* (data) [optional]
            | {
            |   "productAdIdFilter": {"include": ["string"]},
            |   "adGroupIdFilter": {"include": ["string"]},
            |   "campaignIdFilter": {"include": ["string"]},
            |   "stateFilter": {"include": ["ENABLED"]},
            |   "maxResults": 1000,
            |   "nextToken": "string"
            | }

        Returns ApiResponse

            | **productAds**: *list* 0..1000, each with productAdId, adGroupId,
            |     campaignId, retailerId, retailerOfferId, state
            | **nextToken**, **totalResults**
        """
        body = kwargs.pop('body', None)
        return self._request(kwargs.pop('path'), params=kwargs, headers=_HEADERS,
                             **({'data': Utils.convert_body(body, False)} if body is not None else {}))

    @sp_endpoint('/ras/v1/productAds', method='POST',
                 headers=['Amazon-Advertising-API-Scope'])
    def create_product_ads(self, **kwargs) -> ApiResponse:
        r"""
        create_product_ads(body: (dict, str)) -> ApiResponse

        Creates up to 1000 product ads. This changes the account.

        Requires one of these permissions: ["advertiser_campaign_edit"]

        Kwargs:

        **Prefer**: *string* (header) [optional]

        **body**: *dict or str* (data) REQUIRED
            | { "productAds": [ ProductAdInput ] }
            |
            | ProductAdInput {
            |   "campaignId": "string"        [required]
            |   "adGroupId": "string"         [required]
            |   "retailerId": "string"        [required]
            |   "retailerOfferId": "string"   [required]
            |   "state": "ENABLED"            [required]
            | }

        Returns ApiResponse
            207 MultiStatus with **success** and **error** lists.
        """
        body = kwargs.pop('body')
        return self._request(kwargs.pop('path'), params=kwargs, headers=_HEADERS,
                             data=Utils.convert_body(body, False))

    @sp_endpoint('/ras/v1/productAds', method='PUT',
                 headers=['Amazon-Advertising-API-Scope'])
    def update_product_ads(self, **kwargs) -> ApiResponse:
        r"""
        update_product_ads(body: (dict, str)) -> ApiResponse

        Updates up to 1000 product ads. This changes the account.

        Requires one of these permissions: ["advertiser_campaign_edit"]

        Kwargs:

        **Prefer**: *string* (header) [optional]

        **body**: *dict or str* (data) REQUIRED
            | { "productAds": [ ProductAdUpdate ] }
            |
            | ProductAdUpdate {
            |   "productAdId": "string"   [required]
            |   "state"
            | }

        Returns ApiResponse
            207 MultiStatus with **success** and **error** lists.
        """
        body = kwargs.pop('body')
        return self._request(kwargs.pop('path'), params=kwargs, headers=_HEADERS,
                             data=Utils.convert_body(body, False))

    @sp_endpoint('/ras/v1/productAds/delete', method='POST',
                 headers=['Amazon-Advertising-API-Scope'])
    def delete_product_ads(self, **kwargs) -> ApiResponse:
        r"""
        delete_product_ads(body: (dict, str)) -> ApiResponse

        Deletes product ads. This changes the account.

        Requires one of these permissions: ["advertiser_campaign_edit"]

        Kwargs:

        **body**: *dict or str* (data) REQUIRED
            | { "productAdIdFilter": {"include": ["string"]} }    [required]

        Returns ApiResponse
            207 MultiStatus with **success** and **error** lists.
        """
        body = kwargs.pop('body')
        return self._request(kwargs.pop('path'), params=kwargs, headers=_HEADERS,
                             data=Utils.convert_body(body, False))

    # ------------------------------------------------------------------
    # Targets
    # ------------------------------------------------------------------

    @sp_endpoint('/ras/v1/targets/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope'])
    def list_targets(self, **kwargs) -> ApiResponse:
        r"""
        list_targets(body: (dict, str) = None) -> ApiResponse

        Lists targets of Retail Ad Service. Read only.

        Requires one of these permissions: ["advertiser_campaign_edit","advertiser_campaign_view"]

        Kwargs:

        **body**: *dict or str* (data) [optional]
            | {
            |   "targetIdFilter": {"include": ["string"]},
            |   "adGroupIdFilter": {"include": ["string"]},
            |   "campaignIdFilter": {"include": ["string"]},
            |   "keywordFilter": {"include": ["string"], "queryTermMatchType": "BROAD_MATCH"},
            |   "productIdFilter": {"include": ["string"]},
            |   "negativeFilter": {"include": [true]},
            |   "targetLevelFilter": {"include": ["AD_GROUP"]},
            |   "targetTypeFilter": ["KEYWORD"],
            |   "matchTypeFilter": ["EXACT"],
            |   "stateFilter": {"include": ["ENABLED"]},
            |   "maxResults": 1000,
            |   "nextToken": "string"
            | }

            targetType: AUTO, KEYWORD, PRODUCT, PRODUCT_CATEGORY.
            targetLevel: AD_GROUP, CAMPAIGN.

        Returns ApiResponse

            | **targets**: *list* 0..1000, each with targetId, campaignId,
            |     adGroupId, targetType, targetLevel, targetDetails, negative,
            |     bid {bid, currencyCode}, state
            | **nextToken**, **totalResults**
        """
        body = kwargs.pop('body', None)
        return self._request(kwargs.pop('path'), params=kwargs, headers=_HEADERS,
                             **({'data': Utils.convert_body(body, False)} if body is not None else {}))

    @sp_endpoint('/ras/v1/targets', method='POST',
                 headers=['Amazon-Advertising-API-Scope'])
    def create_targets(self, **kwargs) -> ApiResponse:
        r"""
        create_targets(body: (dict, str)) -> ApiResponse

        Creates up to 1000 targets. This changes the account.

        Requires one of these permissions: ["advertiser_campaign_edit"]

        Kwargs:

        **Prefer**: *string* (header) [optional]

        **body**: *dict or str* (data) REQUIRED
            | { "targets": [ TargetInput ] }
            |
            | TargetInput {
            |   "campaignId": "string"     [required]
            |   "adGroupId": "string",
            |   "negative": false           [required]
            |   "state": "ENABLED"          [required]
            |   "targetDetails": {           [required]
            |       "targetType": "KEYWORD", [required] AUTO, KEYWORD, PRODUCT, PRODUCT_CATEGORY
            |       "keywordTarget": {"keyword": "string", "matchType": "BROAD"},
            |       "autoTarget": {"matchType": "KEYWORDS_CLOSE_MATCH"},
            |       "productTarget": {"matchType": "PRODUCT_EXACT",
            |                          "productId": "string",
            |                          "productIdType": "RETAILER_OFFER",
            |                          "retailerId": "string"},
            |       "productCategoryTarget": {"productCategoryRefinement": {...}}
            |   },
            |   "bid": {"bid": 1.0}
            | }

            Auto match types: KEYWORDS_CLOSE_MATCH, KEYWORDS_LOOSE_MATCH,
            PRODUCT_COMPLEMENTS, PRODUCT_SUBSTITUTES.
            Keyword match types: BROAD, EXACT, PHRASE.

        Returns ApiResponse
            207 MultiStatus with **success** and **error** lists.
        """
        body = kwargs.pop('body')
        return self._request(kwargs.pop('path'), params=kwargs, headers=_HEADERS,
                             data=Utils.convert_body(body, False))

    @sp_endpoint('/ras/v1/targets', method='PUT',
                 headers=['Amazon-Advertising-API-Scope'])
    def update_targets(self, **kwargs) -> ApiResponse:
        r"""
        update_targets(body: (dict, str)) -> ApiResponse

        Updates up to 1000 targets. This changes the account.

        Requires one of these permissions: ["advertiser_campaign_edit"]

        Kwargs:

        **Prefer**: *string* (header) [optional]

        **body**: *dict or str* (data) REQUIRED
            | { "targets": [ TargetUpdate ] }
            |
            | TargetUpdate {
            |   "targetId": "string"   [required]
            |   "state", "bid": {"bid": 1.0}
            | }

        Returns ApiResponse
            207 MultiStatus with **success** and **error** lists.
        """
        body = kwargs.pop('body')
        return self._request(kwargs.pop('path'), params=kwargs, headers=_HEADERS,
                             data=Utils.convert_body(body, False))

    @sp_endpoint('/ras/v1/targets/delete', method='POST',
                 headers=['Amazon-Advertising-API-Scope'])
    def delete_targets(self, **kwargs) -> ApiResponse:
        r"""
        delete_targets(body: (dict, str)) -> ApiResponse

        Deletes targets. This changes the account.

        Requires one of these permissions: ["advertiser_campaign_edit"]

        Kwargs:

        **body**: *dict or str* (data) REQUIRED
            | { "targetIdFilter": {"include": ["string"]} }    [required]

        Returns ApiResponse
            207 MultiStatus with **success** and **error** lists.
        """
        body = kwargs.pop('body')
        return self._request(kwargs.pop('path'), params=kwargs, headers=_HEADERS,
                             data=Utils.convert_body(body, False))
