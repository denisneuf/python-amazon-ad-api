"""Combined audiences /dsp/audiences/combinedAudiences.

Contract: Combined Audience API 3.0, the *Combined audiences* entry at the first
level of *Amazon DSP*. Two routes: one creates a combined audience and one reads
it back.

The media types do not match each other. The create takes
``application/vnd.createcombinedaudiencerequestbody.v<n>+json`` and answers
``application/vnd.createcombinedaudienceresponse.v<n>+json``; the read answers
``application/vnd.getcombinedaudiencedetailsresponse.v<n>+json``. Each method
builds its own from a version argument.

Headers: ``Amazon-Advertising-API-ClientId`` and
``Amazon-Advertising-API-Scope``, both required, and only those. The advertiser
goes in the query string as ``advertiserId``.
"""

from ad_api.base import Client, sp_endpoint, fill_query_params, ApiResponse, Utils


class DspCombinedAudiences(Client):
    r"""Combined audiences - /dsp/audiences/combinedAudiences

    Documentation: https://advertising.amazon.com/API/docs/en-us/dsp-combined-audiences
    """

    @sp_endpoint('/dsp/audiences/combinedAudiences', method='POST',
                 headers=['Amazon-Advertising-API-Scope'])
    def create_combined_audience(self, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Creates a combined audience from the ones it is built on.

        Query [Required]

        - ``advertiserId`` (str): the DSP advertiser. [required]

        Request Body [Required]
            The body the contract publishes for a combined audience: its name
            and the audiences or expressions it combines.

        Keyword Args

        - ``version`` (str): media type version, used for the body and for the
          answer. Defaults to ``1``. [optional]

        Returns
            ApiResponse, ``200``, with the created audience.
        """
        request_type = ('application/vnd.createcombinedaudiencerequestbody.v'
                        + version + '+json')
        accept = ('application/vnd.createcombinedaudienceresponse.v'
                  + version + '+json')
        headers = {'Accept': accept, 'Content-Type': request_type}
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path')),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/audiences/combinedAudiences/{}', method='GET',
                 headers=['Amazon-Advertising-API-Scope'])
    def get_combined_audience(self, audienceId, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Reads one combined audience. Read only.

        Path Parameters

        - ``audienceId`` (str): the combined audience. [required]

        Query [Required]

        - ``advertiserId`` (str): the DSP advertiser. [required]

        Keyword Args

        - ``version`` (str): media type version. Defaults to ``1``. [optional]

        Returns
            ApiResponse, ``200``, with the audiences the combination holds.
        """
        accept = ('application/vnd.getcombinedaudiencedetailsresponse.v'
                  + version + '+json')
        headers = {'Accept': accept}
        return self._request(fill_query_params(kwargs.pop('path'), audienceId),
                             params=kwargs, headers=headers)
