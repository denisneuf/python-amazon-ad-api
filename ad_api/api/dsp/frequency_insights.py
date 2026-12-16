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

        Request Body [Optional]
            Media type: ``application/vnd.dspFrequencyDistributionInsight.v{version}+json``
            | **filters** (object): Filter criteria for the insight query. [optional]
            |   **campaignIdFilter** (object): Filter by campaign IDs.
            |     **campaignIds** (list[str]): Array of campaign IDs.
            |   **adGroupIdFilter** (object): Filter by ad group IDs.
            |     **adGroupIds** (list[str]): Array of ad group IDs.
            |   **advertiserIdFilter** (object): Filter by advertiser IDs.
            |     **advertiserIds** (list[str]): Array of advertiser IDs.
            |   **dateRange** (object): Date range for the insight.
            |     **startDate** (str): Start date (YYYY-MM-DD).
            |     **endDate** (str): End date (YYYY-MM-DD).
            | **pagination** (object): Pagination settings.
            |   **maxResults** (int): Page size [1,1000], default 100.
            |   **nextToken** (str): Pagination token from previous response.

        Keyword Args

        - ``version`` (str): media type version. Defaults to ``1``. [optional]
        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, ``200``, with the distribution.
            Response schema: ``FrequencyDistributionInsightsResponse``.
            | **insights** (list): Array of insight objects.
            |   Each: **frequency** (int), **uniqueUsers** (int), **impressions** (int),
            |     **date** (str), **campaignId** (str), **adGroupId** (str).
            | **nextToken** (str): Pagination token for next page.
            | **totalResults** (int): Total matching results.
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

        Request Body [Optional]
            Media type: ``application/vnd.dspFrequencySavingsInsight.v{version}+json``
            | **filters** (object): Filter criteria for the insight query. [optional]
            |   **campaignIdFilter** (object): Filter by campaign IDs.
            |     **campaignIds** (list[str]): Array of campaign IDs.
            |   **adGroupIdFilter** (object): Filter by ad group IDs.
            |     **adGroupIds** (list[str]): Array of ad group IDs.
            |   **advertiserIdFilter** (object): Filter by advertiser IDs.
            |     **advertiserIds** (list[str]): Array of advertiser IDs.
            |   **frequencyCap** (int): The frequency cap to evaluate.
            |   **dateRange** (object): Date range for the insight.
            |     **startDate** (str): Start date (YYYY-MM-DD).
            |     **endDate** (str): End date (YYYY-MM-DD).
            | **pagination** (object): Pagination settings.
            |   **maxResults** (int): Page size [1,1000], default 100.
            |   **nextToken** (str): Pagination token from previous response.

        Keyword Args

        - ``version`` (str): media type version. Defaults to ``1``. [optional]
        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, ``200``, with the savings.
            Response schema: ``FrequencySavingsInsightsResponse``.
            | **insights** (list): Array of insight objects.
            |   Each: **frequencyCap** (int), **estimatedSavings** (float),
            |     **estimatedImpressionsSaved** (int), **estimatedCostSaved** (float),
            |     **date** (str), **campaignId** (str), **adGroupId** (str).
            | **nextToken** (str): Pagination token for next page.
            | **totalResults** (int): Total matching results.
        """
        media_type = ('application/vnd.dspFrequencySavingsInsight.v'
                      + version + '+json')
        headers = {'Accept': media_type, 'Content-Type': media_type}
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path')),
                             data=body, params=kwargs, headers=headers)