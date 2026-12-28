from ad_api.base import Client, sp_endpoint, ApiResponse, Utils

class DealPerformances(Client):
    r"""
    DealPerformances(account='default', marketplace: Marketplaces = Marketplaces.EU, credentials=None, debug=False)

    Amazon Ads API v1 - unified DealPerformances endpoints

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
    @sp_endpoint('/adsApi/v1/query/dealPerformances', method='POST', headers=['Amazon-Ads-AccountId', 'Amazon-Advertising-API-Manager-Account'])
    def query_deal_performances(self, **kwargs) -> ApiResponse:
        r"""
        query_deal_performances(body: dict) -> ApiResponse

        Amazon Ads API v1 - Query Deal Performances (operationId: QueryDealPerformance)

        Query performance metrics for multiple deals in one request.

        Request Body [Required]
            | **adProductFilter** (DealPerformanceAdProductFilter) : [required]
                | **include** (list<AdProduct>) : [required] 1..1 items
            | **advertisingDealIdFilter** (DealPerformanceAdvertisingDealIdFilter) : [required]
                | **include** (list<string>) : [required] 1..1000 items
            | **maxResults** (int) : [optional] default 100 range 1..1000 int32
            | **nextToken** (string) : [optional]
            | **performanceEndDateFilter** (DealPerformancePerformanceEndDateFilter) : [optional]
                | **include** (list<string>) : [required] 1..1 items
            | **performanceStartDateFilter** (DealPerformancePerformanceStartDateFilter) : [optional]
                | **include** (list<string>) : [required] 1..1 items

        Returns
            ApiResponse (200)

            | **dealPerformances** (list<DealPerformance>) : [optional] 0..1000 items
                | **adProduct** (AdProduct) : [required] Enum [ AMAZON_DSP ]
                | **advertisingDealId** (string) : [required] Reference to the associated advertising deal.
                | **availsByDeviceType** (list<AvailsForDeviceType>) : [optional] A list of avails broken down by device type. 0..30 items
                    | **deviceType** (DeviceType) : [required] Enum [ CONNECTED_DEVICE, CONNECTED_TV, DESKTOP, MOBILE, UNKNOWN ]
                    | **impressionOpportunities** (int) : [required] The number of impression opportunities per day per device. range 0..9223372036854776000 int64
                | **availsTotal** (int) : [optional] The total number of impression opportunities. range 0..9223372036854776000 int64
                | **averageCpm** (float) : [optional] Historical cost per thousand impressions over the period of time specified. double
                | **bidRequests** (int) : [optional] The volume of bids with this deal ID that are eligible for the Amazon DSP. range 0..9223372036854776000 int64
                | **bidResponses** (int) : [optional] The number of bid responses sent back to SSP or publisher for the applicable deal ID. range 0..9223372036854776000 int64
                | **clickthroughCount** (int) : [optional] The number of times an ad is clicked. range 0..9223372036854776000 int64
                | **completionCount** (int) : [optional] The number of times a video or audio ad is completed. range 0..9223372036854776000 int64
                | **conversionCount** (int) : [optional] The number of times an impression resulted in an action. range 0..9223372036854776000 int64
                | **dealPerformanceId** (string) : [required] A unique identifier for the performance record.
                | **measurableImpressions** (int) : [optional] The number of impressions that were measurable. range 0..9223372036854776000 int64
                | **metricsLastUpdated** (string) : [optional] Last time the metrics were updated. date-time
                | **performanceEndDate** (string) : [optional] End date for performance metrics period. date-time
                | **performanceStartDate** (string) : [optional] Start date for performance metrics period. date-time
                | **recognizedBids** (int) : [optional] The number of bid requests which include a recognized deal ID. This is divided by total bid requests for the deal to get recognition rate. range 0..9223372036854776000 int64
                | **totalImpressions** (int) : [optional] The number of times an advertisement was displayed. range 0..9223372036854776000 int64
                | **totalSpend** (float) : [optional] The total amount spent on the deal over the period of time specified. double
                | **viewableImpressions** (int) : [optional] The number of impressions that were viewable. range 0..9223372036854776000 int64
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
