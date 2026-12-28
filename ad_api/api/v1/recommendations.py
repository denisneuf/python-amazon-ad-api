from ad_api.base import Client, sp_endpoint, ApiResponse, Utils


class Recommendations(Client):
    r"""
    Recommendations(account='default', marketplace: Marketplaces = Marketplaces.EU, credentials=None, debug=False)

    Amazon Ads API v1 - recommendations

    Three routes, two of them generic and one per product:

        POST /adsApi/v1/query/recommendations      QueryRecommendation
        GET  /adsApi/v1/recommendations            ListRecommendation
        POST /adsApi/v1/create/recommendations/sb  SBCreateRecommendation

    Only the create carries a product suffix in its path. The query and the
    list are generic and take the product in ``adProductFilter``, so a
    Sponsored Products or Sponsored Display create would sit beside the SB one
    under its own suffix without touching these two.

    The query requires ``accessRequestedAccounts``, the same account selector
    the v1 reports family uses, so the account travels in the body and not only
    in the headers.
    """

    @sp_endpoint('/adsApi/v1/query/recommendations', method='POST', headers=[])
    def query_recommendations(self, **kwargs) -> ApiResponse:
        r"""
        query_recommendations(body: dict) -> ApiResponse

        Amazon Ads API v1 - Query Recommendations (operationId: QueryRecommendation)

        Request Body [Required]
            | **accessRequestedAccounts** (list<QueryRecommendationRequestAccessRequestedAccountItem>) : [required] 1..2000, each item is either {advertiserAccountId} or {managerAccountId}
            | **adProductFilter** (dict) [optional]
            | **recommendationTypeFilter** (dict) [optional]
            | **recommendationTypeDetailsFilter** (dict) [optional]
            | **marketplacesFilter** (dict) [optional]
            | **languageFilter** (dict) [optional]
            | **maxResults** (int) : 1..300, default 100
            | **nextToken** (string)

        Returns
            | **recommendations** (list<Recommendation>) : 0..300
            | **totalResults** (int)
            | **nextToken** (string)

        Headers
            | **Amazon-Ads-ClientId** (string) [required] sent by the base Client
              on every call.

        The accounts travel in the body through ``accessRequestedAccounts``,
        each item naming an ``advertiserAccountId`` or a ``managerAccountId``.
        The contract also declares Amazon-Ads-AccountId as optional here.

        Requires one of these permissions:
            adv_billing_view, nemo_transactions_edit, user_edit, reports_view,
            view_performance_dashboard, campaign_confidential_data_view,
            inventory_confidential_data_view, nemo_report_view, brand_posts_view,
            account_edit, amazon_stores_view, advertiser_campaign_view,
            campaign_edit, MasterAccount_Manager, user_view, nemo_transactions_view,
            MasterAccount_Viewer, brand_posts_admin, adv_billing_edit, reports_edit,
            ManagerAccount_Dev, advertiser_campaign_edit, account_view,
            amazon_stores_edit, brand_posts_edit, campaign_view, nemo_report_edit
        """
        schema_version = 'application/json'
        headers = {"Accept": schema_version, "Content-Type": schema_version}

        # Optional account header, taken from kwargs and removed before the
        # call is built: left in kwargs it would travel in the query string.
        account_id = kwargs.pop('account_id', None)
        if account_id:
            headers["Amazon-Ads-AccountId"] = account_id

        return self._request(kwargs.pop('path'), data=Utils.convert_body(kwargs.pop('body'), False), params=kwargs, headers=headers)

    @sp_endpoint('/adsApi/v1/recommendations', method='GET', headers=['Amazon-Ads-AccountId'])
    def list_recommendations(self, **kwargs) -> ApiResponse:
        r"""
        list_recommendations(**params) -> ApiResponse

        Amazon Ads API v1 - List Recommendations (operationId: ListRecommendation)

        A GET with query parameters, not a body.

        Headers
            | **Amazon-Ads-AccountId** (string) [optional] advertiser account
            | **Amazon-Ads-Manager-AccountId** (string) [optional] manager account
        Parameters
            | **nextToken**, **maxResults** (1..300), **adProduct**, **marketplace**, **language**, **recommendationType**

        The account travels in the headers, and since 2026-11-11 the contract
        marks both of them optional: the list can be read for an advertiser
        account or for a manager account. Pass ``account_id=`` or
        ``manager_id=``; each becomes its own header and neither reaches the
        query string.

        Returns
            | **recommendations** (list<Recommendation>) : 0..300
            | **totalResults** (int)
            | **nextToken** (string)

        Query parameters
            | **languageLocaleIso** (LanguageLocaleIso) : [optional] A combination of ISO-639 standard for language code and ISO-3166 for country code. Enum [ ak-GH, am-ET, an-ES, ar-AE, as-IN, av-RU, ay-BO, ba-RU, be-BY, bg-BG, bh-IN, bi-VU, bm-ML, bo-CN, bs-BA, ca-ES, ce-RU, ch-GU, de-DE, el-GR, en-AE, en-AU, en-CA, en-GB, en-IN, en-SG, en-US, eo-INT, es-CO, es-ES, es-MX, et-EE, eu-ES, fa-IR, fi-FI, fj-FJ, fo-FO, fr-CA, fr-FR, fy-NL, ga-IE, gd-GB, gl-ES, gn-PY, gu-IN, gv-IM, ha-NG, he-IL, hi-IN, ho-PG, hr-HR, ht-HT, hu-HU, hy-AM, hz-NA, ia-INT, id-ID, ie-INT, ig-NG, ii-CN, ik-US, io-INT, is-IS, it-IT, iu-CA, ja-JP, jv-ID, ka-GE, kg-CD, ki-KE, kj-NA, kk-KZ, kl-GL, km-KH, kn-IN, ko-KR, kr-NG, ks-IN, ku-TR, kv-RU, kw-GB, ky-KG, la-VA, lb-LU, lg-UG, li-NL, ln-CD, lo-LA, lt-LT, lu-CD, lv-LV, mg-MG, mh-MH, mi-NZ, mk-MK, ml-IN, mn-MN, mr-IN, ms-MY, mt-MT, my-MM, na-NR, nb-NO, nd-ZW, ne-NP, ng-NA, nl-NL, nn-NO, no-NO, nr-ZA, nv-US, ny-MW, oc-FR, oj-CA, om-ET, or-IN, os-RU, pa-IN, pi-IN, pl-PL, ps-AF, pt-BR, pt-PT, qu-PE, rm-CH, rn-BI, ro-RO, ru-RU, rw-RW, sa-IN, sc-IT, sd-PK, se-NO, sg-CF, si-LK, sk-SK, sl-SI, sm-WS, sn-ZW, so-SO, sq-AL, sr-RS, ss-SZ, st-LS, su-ID, sv-SE, sw-TZ, ta-IN, te-IN, tg-TJ, th-TH, ti-ET, tk-TM, tl-PH, tn-BW, to-TO, tr-TR, ts-ZA, tt-RU, tw-GH, ty-PF, ug-CN, uk-UA, ur-PK, uz-UZ, ve-ZA, vi-VN, vo-INT, wa-BE, wo-SN, xh-ZA, yi-IL, yo-NG, za-CN, zh-CN, zh-TW, zu-ZA ]
            | **recommendationTypeEnum** (RecommendationTypeEnum) : [optional] The unique identifier of the recommendation type. Used to classify and group similar recommendations (e.g. 'BRANDED_KEYWORD'). Enum [ BID, BRAND_PRODUCT_KEYWORD, BRAND_PRODUCT_SEGMENT, KEYWORD_TARGETING, PRODUCT_CATEGORY_TARGETING, PRODUCT_READINESS, PRODUCT_SEGMENT, PRODUCT_TARGETING, PROGRAMMATIC_GUARANTEED_LINE_BUDGET ]

        Headers
            | **Amazon-Ads-ClientId** (string) : [required] The identifier of a client associated with a 'Login with Amazon' account.

        Requires one of these permissions:
            adv_billing_view, nemo_transactions_edit, user_edit, reports_view,
            view_performance_dashboard, campaign_confidential_data_view,
            inventory_confidential_data_view, nemo_report_view, brand_posts_view,
            account_edit, amazon_stores_view, advertiser_campaign_view,
            campaign_edit, MasterAccount_Manager, user_view, nemo_transactions_view,
            MasterAccount_Viewer, brand_posts_admin, adv_billing_edit, reports_edit,
            ManagerAccount_Dev, advertiser_campaign_edit, account_view,
            amazon_stores_edit, brand_posts_edit, campaign_view, nemo_report_edit
        """
        path = kwargs.pop('path')
        params = dict(kwargs)

        # Optional account headers, taken from kwargs and removed before the
        # call is built: left in kwargs they would travel in the query string.
        account_id = params.pop('account_id', None)
        manager_id = params.pop('manager_id', None)
        headers = {}
        if account_id:
            headers["Amazon-Ads-AccountId"] = account_id
        if manager_id:
            headers["Amazon-Ads-Manager-AccountId"] = manager_id

        return self._request(path, params=params, headers=headers or None)

    @sp_endpoint('/adsApi/v1/create/recommendations/sb', method='POST', headers=['Amazon-Ads-AccountId', 'Amazon-Advertising-API-Scope'])
    def create_recommendations_sb(self, **kwargs) -> ApiResponse:
        r"""
        create_recommendations_sb(body: dict) -> ApiResponse

        Amazon Ads API v1 - Create Sponsored Brands Recommendation (operationId: SBCreateRecommendation)

        Create recommendations

        Request Body [Required]
            | **recommendations** (list<SBRecommendationCreate>) : [optional] 1..1 items
                | **recommendationType** (string) : [required] A unique value to indicate similar recommendations, used for internal purposes only
                | **recommendationTypeDetails** (SBCreateRecommendationTypeDetails) : [optional]

        Returns
            ApiResponse (207)

            | **error** (list<ErrorsIndex>) : [optional] 0..1 items
            | **success** (list<SBRecommendationMultiStatusSuccess>) : [optional] 0..1 items
                | **index** (int) : [required] range 0..0; int32
                | **recommendation** (SBRecommendation) : [required]

            207 MultiStatus: inspect ``error`` and ``success`` in the payload
            to know which items succeeded and which failed.

        Headers
            | **Amazon-Ads-AccountId** (string) : [optional] The identifier of an Amazon Ads Advertiser Account.
            | **Amazon-Ads-ClientId** (string) : [required] The identifier of a client associated with a 'Login with Amazon' account.
            | **Amazon-Advertising-API-Scope** (string) : [optional] The identifier of a profile associated with the advertiser account. Use GET method on Profiles resource to list profiles associated with the access token passed in the HTTP Authorization header and choose profile id profileId from the response to pass it as input.

        Requires one of these permissions:
            advertiser_campaign_view
        """
        schema_version = 'application/json'
        headers = {"Accept": schema_version, "Content-Type": schema_version}

        # Optional advertiser account header, taken from kwargs and removed
        # before the call is built: left in kwargs it would travel in the query.
        account_id = kwargs.pop('account_id', None)
        if account_id:
            headers["Amazon-Ads-AccountId"] = account_id

        return self._request(kwargs.pop('path'), data=Utils.convert_body(kwargs.pop('body'), False), params=kwargs, headers=headers)
