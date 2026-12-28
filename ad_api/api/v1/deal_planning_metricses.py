from ad_api.base import Client, sp_endpoint, ApiResponse, Utils

class DealPlanningMetricses(Client):
    r"""
    DealPlanningMetricses(account='default', marketplace: Marketplaces = Marketplaces.EU, credentials=None, debug=False)

    Amazon Ads API v1 - unified DealPlanningMetricses endpoints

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
    @sp_endpoint('/adsApi/v1/query/dealPlanningMetricses', method='POST', headers=['Amazon-Ads-AccountId', 'Amazon-Advertising-API-Manager-Account'])
    def query_deal_planning_metricses(self, **kwargs) -> ApiResponse:
        r"""
        query_deal_planning_metricses(body: dict) -> ApiResponse

        Amazon Ads API v1 - Query Deal Planning Metricses (operationId: QueryDealPlanningMetrics)

        Query deal planning metrics for specified deals, with optional metric range filters and sort.

        Request Body [Required]
            | **adProductFilter** (DealPlanningMetricsAdProductFilter) : [required]
                | **include** (list<AdProduct>) : [required] 1..1 items
            | **advertisingDealIdFilter** (DealPlanningMetricsAdvertisingDealIdFilter) : [required]
                | **include** (list<string>) : [required] 1..10000 items
            | **clickThroughRateFilter** (DealPlanningMetricsClickThroughRateFilter) : [optional]
                | **max** (float) : [optional] double
                | **min** (float) : [optional] double
            | **currencyFilter** (DealPlanningMetricsCurrencyCodeFilter) : [optional]
                | **include** (list<CurrencyCode>) : [required] 1..1 items
            | **effectiveCPMFilter** (DealPlanningMetricsEffectiveCPMFilter) : [optional]
                | **max** (float) : [optional] double
                | **min** (float) : [optional] double
            | **maxResults** (int) : [optional] default 100 range 1..2000 int32
            | **measuredRateFilter** (DealPlanningMetricsMeasuredRateFilter) : [optional]
                | **max** (float) : [optional] double
                | **min** (float) : [optional] double
            | **nextToken** (string) : [optional]
            | **sort** (list<DealPlanningMetricsSortOption>) : [optional] 0..1 items
                | **by** (DealPlanningMetricsSortOptionsFields) : [required] Enum [ clickThroughRate, effectiveCPM, measuredRate, videoCompletionRate, viewRate, viewableCPM ]
                | **direction** (SortDirection) : [optional] Enum [ ASCENDING, DESCENDING ]
            | **videoCompletionRateFilter** (DealPlanningMetricsVideoCompletionRateFilter) : [optional]
                | **max** (float) : [optional] double
                | **min** (float) : [optional] double
            | **viewRateFilter** (DealPlanningMetricsViewRateFilter) : [optional]
                | **max** (float) : [optional] double
                | **min** (float) : [optional] double
            | **viewableCPMFilter** (DealPlanningMetricsViewableCPMFilter) : [optional]
                | **max** (float) : [optional] double
                | **min** (float) : [optional] double

        Returns
            ApiResponse (200)

            | **dealPlanningMetricses** (list<DealPlanningMetrics>) : [optional] 0..2000 items
                | **adProduct** (AdProduct) : [required] Enum [ AMAZON_DSP ]
                | **advertisingDealId** (string) : [required] Reference to the associated advertising deal.
                | **clickThroughRate** (float) : [optional] Rate of delivered ad impressions that users clicked on. double
                | **currency** (CurrencyCode) : [optional] Enum [ AED, AUD, BRL, CAD, CNY, EUR, GBP, INR, JPY, MXN, SAR, SEK, SGD, TRY, USD ]
                | **dealPlanningMetricsId** (string) : [required] A unique identifier for the planning metrics record.
                | **effectiveCPM** (float) : [optional] Effective CPM actually cleared for impressions. double
                | **measuredRate** (float) : [optional] Rate of impressions that were measurable for viewability. double
                | **videoCompletionRate** (float) : [optional] Rate of video ad views that were viewed to completion (video end). double
                | **viewRate** (float) : [optional] Rate of ad impressions that were measured as viewable. double
                | **viewableCPM** (float) : [optional] Average CPM actually cleared for impressions that were deemed in view. double
            | **nextToken** (string) : [optional]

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
