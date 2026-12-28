from ad_api.base import Client, sp_endpoint, ApiResponse, Utils


class CampaignForecasts(Client):
    r"""
    CampaignForecasts(account='default', marketplace: Marketplaces = Marketplaces.EU, credentials=None, debug=False)

    Amazon Ads API v1 - unified CampaignForecasts endpoints

    The v1 API is not split by product: calls go to the same
    ``/adsApi/v1/...`` resource family. See each method for the
    request body, headers and permissions its contract declares.
    """

    @sp_endpoint('/adsApi/v1/retrieve/campaignForecasts/dsp', method='POST', headers=['Amazon-Ads-AccountId'])
    def retrieve_dsp_campaign_forecasts(self, **kwargs) -> ApiResponse:
        r"""
        retrieve_dsp_campaign_forecasts(body: dict) -> ApiResponse

        Amazon Ads API v1 - Retrieve Campaign Forecast (operationId: DSPRetrieveCampaignForecast)

        Retrieve campaign forecast

        Request Body [Required]
            | **campaignForecastDescriptions** (list<DSPCampaignForecastDescription>) : [required] 1..1 items
                | **campaignId** (string) : [required] The unique identifier of the campaign.
                | **enabledFeatures** (DSPEnabledFeaturesInCampaignForecast) : [optional]
                    | **campaignSettingsCache** (bool) : [optional] Describe if the forecast will use cached settings of a campaign.
                    | **curve** (bool) : [optional] Describe if the user want to see curve or not.
                    | **deliveryMetrics** (bool) : [optional] Describe if the user wants to see delivery metrics, e.g. spend, projected spend, additional spend potential, and delivery rate.
                    | **insights** (bool) : [optional] Describe if the user want to see detailed insights for leading drivers of forecast results.
                    | **metrics** (DSPForecastMetricsDescription) : [optional]
                        | **allMetrics** (bool) : [required] If it is true, all the supported metrics would return.
                        | **selectedMetrics** (list<DSPSelectedForecastMetric>) : [optional] The list of selected metrics in order. Enum [ AIMP, AREA, CAS, CPA, CPC, CPM, DC, EIMP, EIMPCR, EREA, EREACR, IREA, ROAS, TAS, TASCR ]
                    | **replanning** (bool) : [optional] Describe if the forecast will show replanning recommendation.
                | **flightIds** (list<string>) : [optional] The unique identifier of the flight.
                | **replanningSettings** (DSPReplanningSettings) : [optional] Proposed campaign, adGroups, flights, targets and tags to forecast instead of the saved settings.

        Returns
            ApiResponse (207)

            | **error** (list<ErrorsIndex>) : [optional] 0..1 items
            | **success** (list<DSPCampaignForecastMultiStatusSuccess>) : [optional] 0..1 items
                | **campaignForecast** (DSPCampaignForecast) : [required]
                    | **availableForecastFlights** (list<DSPForecastFlight>) : [optional] The combination of existing flight settings and proposed flight settings based on forecasting.
                    | **campaignDisplayName** (string) : [required] The display name of the campaign used for the forecast.
                    | **campaignForecastDescription** (DSPCampaignForecastDescription) : [required]
                    | **campaignGoalSettings** (DSPGoalSettings) : [optional] goal Enum [ AWARENESS, CONSIDERATION, CONVERSIONS ]; kpi Enum [ CLICK_THROUGH_RATE, COMBINED_RETURN_ON_AD_SPEND, COST_PER_ACTION, COST_PER_CLICK, COST_PER_CONVERSION_OFF_AMAZON, COST_PER_DETAIL_PAGE_VIEW, COST_PER_FIRST_APP_OPEN, COST_PER_INSTALL, COST_PER_SIGN_UP, COST_PER_UNSKIPPED_IMPRESSION, COST_PER_VIDEO_COMPLETION, DETAIL_PAGE_VIEW_RATE, FREQUENCY_AVERAGE, REACH, RETURN_ON_AD_SPEND, ROAS, ROAS_COMBINED, ROAS_PROMOTED, TOTAL_RETURN_ON_AD_SPEND, VIDEO_COMPLETION_RATE ]
                    | **creationDateTime** (string) : [required] The creation date of the campaign forecast.
                    | **flightForecasts** (list<DSPFlightForecast>) : [optional] The forecast results of multiple flights of the campaign.
                    | **hasExistingGuidance** (bool) : [optional]
                | **index** (int) : [required]

            207 MultiStatus: inspect ``error`` and ``success`` in the payload
            to know which items succeeded and which failed.

        Headers
            | **Amazon-Ads-AccountId** (string) : [required] The identifier of an Amazon Ads Advertiser Account.
            | **Amazon-Ads-ClientId** (string) : [required] The identifier of a client associated with a 'Login with Amazon' account.

        Requires one of these permissions:
            campaign_view, advertiser_campaign_view
        """
        schema_version = 'application/json'
        headers = {"Accept": schema_version, "Content-Type": schema_version}
        account_id = kwargs.pop('account_id', None)
        if account_id:
            headers["Amazon-Ads-AccountId"] = account_id
        return self._request(kwargs.pop('path'), data=Utils.convert_body(kwargs.pop('body'), False), params=kwargs, headers=headers)
