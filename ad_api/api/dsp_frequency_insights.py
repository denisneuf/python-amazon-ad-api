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
    """

    @sp_endpoint('/dsp/v1/frequencyDistributionInsights/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope',
                          'Amazon-Ads-AccountId'])
    def list_frequency_distribution_insights(self, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Lists the frequency distribution insights: how many unique users saw the
        ads once, twice, and so on up to ten or more. Read only.

        Request Body [Required]
            | **filters** (object): what to measure, as the contract publishes.

        Request Body [Optional]
            | **maxResults** (int): page size.
            | **nextToken** (str): token from a previous answer.

        Keyword Args

        - ``version`` (str): media type version. Defaults to ``1``. [optional]

        Returns
            ApiResponse, ``200``, with the distribution.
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

        Request Body [Required]
            | **filters** (object): what to measure, as the contract publishes.

        Request Body [Optional]
            | **maxResults** (int): page size.
            | **nextToken** (str): token from a previous answer.

        Keyword Args

        - ``version`` (str): media type version. Defaults to ``1``. [optional]

        Returns
            ApiResponse, ``200``, with the savings.
        """
        media_type = ('application/vnd.dspFrequencySavingsInsight.v'
                      + version + '+json')
        headers = {'Accept': media_type, 'Content-Type': media_type}
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path')),
                             data=body, params=kwargs, headers=headers)
