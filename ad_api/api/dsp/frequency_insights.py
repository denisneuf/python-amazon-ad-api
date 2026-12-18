"""Frequency insights /dsp/v1.

Contract: D16GDspApiActionableInsights 3.0, the *Frequency Savings Insight* entry
at the first level of *Amazon DSP*. Two read routes, both ``POST`` because the
body carries the filters, and each with its **own** media type:

- ``/dsp/v1/frequencyDistributionInsights/list``
  ``application/vnd.dspFrequencyDistributionInsight.v<n>+json``
- ``/dsp/v1/frequencySavingsInsights/list``
  ``application/vnd.dspFrequencySavingsInsight.v<n>+json``

They are not interchangeable: the first counts unique users per frequency band,
the second says what an adjusted frequency would have saved.

Headers: ``Amazon-Advertising-API-ClientId``, ``Amazon-Advertising-API-Scope``
and ``Amazon-Advertising-AccountId``, all required. The client knows the third as
``Amazon-Ads-AccountId``, so that is the one declared. Success is **200**.
"""

from ad_api.base import Client, sp_endpoint, fill_query_params, ApiResponse, Utils


class DspFrequencyInsights(Client):
    r"""Frequency insights - /dsp/v1

    Documentation: https://advertising.amazon.com/API/docs/en-us/dsp-freq-insight

    Provides frequency distribution and savings insights for DSP campaigns.
    Each endpoint uses its own versioned vendor media type:
    - Distribution: ``application/vnd.dspFrequencyDistributionInsight.v{version}+json``
    - Savings: ``application/vnd.dspFrequencySavingsInsight.v{version}+json``
    Requires all three headers: ``ClientId``, ``Scope``, ``AccountId``.
    ``selector`` chooses ``profile_id`` | ``account_id``. Reads: **200**.
    """

    @sp_endpoint('/dsp/v1/frequencyDistributionInsights/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope',
                          'Amazon-Ads-AccountId'])
    def list_frequency_distribution_insights(self, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Lists the frequency distribution insights: how many unique users saw the
        ads once, twice, and so on up to ten or more. Read only.

        **version** (str): Media type version, e.g., ``1`` [optional]

        **selector** (str): ``profile_id`` or ``account_id`` [optional]

        Request Body [Optional]
            Media type: ``application/vnd.dspFrequencyDistributionInsight.v{version}+json``

            .. list-table::
               :header-rows: 1
               :widths: 30 20 10 40

               * - Field
                 - Type
                 - Required
                 - Description
               * - **filters**
                 - object
                 - No
                 - Filter criteria for the insight query.
               * - **filters.campaignIdFilter**
                 - object
                 - No
                 - Filter by campaign IDs.
               * - **filters.campaignIdFilter.campaignIds**
                 - list[str]
                 - No
                 - Array of campaign IDs.
               * - **filters.adGroupIdFilter**
                 - object
                 - No
                 - Filter by ad group IDs.
               * - **filters.adGroupIdFilter.adGroupIds**
                 - list[str]
                 - No
                 - Array of ad group IDs.
               * - **filters.advertiserIdFilter**
                 - object
                 - No
                 - Filter by advertiser IDs.
               * - **filters.advertiserIdFilter.advertiserIds**
                 - list[str]
                 - No
                 - Array of advertiser IDs.
               * - **filters.dateRange**
                 - object
                 - No
                 - Date range for the insight.
               * - **filters.dateRange.startDate**
                 - str
                 - No
                 - Start date (YYYY-MM-DD).
               * - **filters.dateRange.endDate**
                 - str
                 - No
                 - End date (YYYY-MM-DD).
               * - **pagination**
                 - object
                 - No
                 - Pagination settings.
               * - **pagination.maxResults**
                 - int
                 - No
                 - Page size [1,1000], default 100.
               * - **pagination.nextToken**
                 - str
                 - No
                 - Pagination token from previous response.

        Headers

        - **Amazon-Advertising-API-ClientId** (str, required): Client identifier.
        - **Amazon-Advertising-API-Scope** (str, required): Profile identifier.
        - **Amazon-Ads-AccountId** (str, required): Account identifier.
        - **Content-Type**: versioned media type (set automatically)
        - **Accept**: versioned media type (set automatically)

        Returns

        ApiResponse: ``200``, with the distribution.

        .. list-table::
           :header-rows: 1
           :widths: 30 20 50

           * - Field
             - Type
             - Description
           * - **insights**
             - list
             - Array of insight objects.
           * - **insights[].frequency**
             - int
             - Frequency band.
           * - **insights[].uniqueUsers**
             - int
             - Number of unique users.
           * - **insights[].impressions**
             - int
             - Number of impressions.
           * - **insights[].date**
             - str
             - Date of the insight.
           * - **insights[].campaignId**
             - str
             - Campaign identifier.
           * - **insights[].adGroupId**
             - str
             - Ad group identifier.
           * - **nextToken**
             - str
             - Pagination token for next page.
           * - **totalResults**
             - int
             - Total matching results.

        Error responses: ``400``, ``401``, ``403``, ``429``, ``500`` as application/json Error object.
        """
        media_type = ('application/vnd.dspFrequencyDistributionInsight.v'
                      + version + '+json')
        headers = {'Accept': media_type, 'Content-Type': media_type}
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path')),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/v1/frequencySavingsInsights/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope',
                          'Amazon-Ads-AccountId'])
    def list_frequency_savings_insights(self, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Lists the frequency savings insights: what a different frequency cap would
        have cost or saved. Read only.

        **version** (str): Media type version, e.g., ``1`` [optional]

        **selector** (str): ``profile_id`` or ``account_id`` [optional]

        Request Body [Optional]
            Media type: ``application/vnd.dspFrequencySavingsInsight.v{version}+json``

            .. list-table::
               :header-rows: 1
               :widths: 30 20 10 40

               * - Field
                 - Type
                 - Required
                 - Description
               * - **filters**
                 - object
                 - No
                 - Filter criteria for the insight query.
               * - **filters.campaignIdFilter**
                 - object
                 - No
                 - Filter by campaign IDs.
               * - **filters.campaignIdFilter.campaignIds**
                 - list[str]
                 - No
                 - Array of campaign IDs.
               * - **filters.adGroupIdFilter**
                 - object
                 - No
                 - Filter by ad group IDs.
               * - **filters.adGroupIdFilter.adGroupIds**
                 - list[str]
                 - No
                 - Array of ad group IDs.
               * - **filters.advertiserIdFilter**
                 - object
                 - No
                 - Filter by advertiser IDs.
               * - **filters.advertiserIdFilter.advertiserIds**
                 - list[str]
                 - No
                 - Array of advertiser IDs.
               * - **filters.frequencyCap**
                 - int
                 - **Yes**
                 - The frequency cap to evaluate.
               * - **filters.dateRange**
                 - object
                 - No
                 - Date range for the insight.
               * - **filters.dateRange.startDate**
                 - str
                 - No
                 - Start date (YYYY-MM-DD).
               * - **filters.dateRange.endDate**
                 - str
                 - No
                 - End date (YYYY-MM-DD).
               * - **pagination**
                 - object
                 - No
                 - Pagination settings.
               * - **pagination.maxResults**
                 - int
                 - No
                 - Page size [1,1000], default 100.
               * - **pagination.nextToken**
                 - str
                 - No
                 - Pagination token from previous response.

        Headers

        - **Amazon-Advertising-API-ClientId** (str, required): Client identifier.
        - **Amazon-Advertising-API-Scope** (str, required): Profile identifier.
        - **Amazon-Ads-AccountId** (str, required): Account identifier.
        - **Content-Type**: versioned media type (set automatically)
        - **Accept**: versioned media type (set automatically)

        Returns

        ApiResponse: ``200``, with the savings.

        .. list-table::
           :header-rows: 1
           :widths: 30 20 50

           * - Field
             - Type
             - Description
           * - **insights**
             - list
             - Array of insight objects.
           * - **insights[].frequencyCap**
             - int
             - Frequency cap evaluated.
           * - **insights[].estimatedSavings**
             - float
             - Estimated savings amount.
           * - **insights[].estimatedImpressionsSaved**
             - int
             - Estimated impressions saved.
           * - **insights[].estimatedCostSaved**
             - float
             - Estimated cost saved.
           * - **insights[].date**
             - str
             - Date of the insight.
           * - **insights[].campaignId**
             - str
             - Campaign identifier.
           * - **insights[].adGroupId**
             - str
             - Ad group identifier.
           * - **nextToken**
             - str
             - Pagination token for next page.
           * - **totalResults**
             - int
             - Total matching results.

        Error responses: ``400``, ``401``, ``403``, ``429``, ``500`` as application/json Error object.
        """
        media_type = ('application/vnd.dspFrequencySavingsInsight.v'
                      + version + '+json')
        headers = {'Accept': media_type, 'Content-Type': media_type}
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path')),
                             data=body, params=kwargs, headers=headers)