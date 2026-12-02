"""Audience Create /dsp/audiences.

Contract: ADSP Audiences 3.0, the *Audience Create* child of *Audiences*. One
route, a POST that writes.

The request and the answer **do not share a name**:
``vnd.dspaudiences`` goes in, ``vnd.dspaudiencesresponse`` comes back. Both take
the version, so it is built twice from the same argument.

``advertiserId`` is a **required query parameter**, not a header. ``ClientId`` is
required; ``Scope`` and ``AccountId`` are optional.

Success is **207**, one result per audience.
"""

from ad_api.base import Client, sp_endpoint, fill_query_params, ApiResponse, Utils


class DspAudienceCreate(Client):
    r"""Audience Create - /dsp/audiences

    Documentation: https://advertising.amazon.com/API/docs/en-us/dsp-audience-create
    """

    @sp_endpoint('/dsp/audiences', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def create_audiences(self, advertiserId, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Creates DSP audiences for an advertiser.

        Query Params

        - ``advertiserId``: the advertiser the audiences belong to. [required]

        Keyword Args

        - ``version`` (str): the version in the media type, ``1``. [optional]
        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, **207** multi-status, one per audience.

        Note
            The request speaks ``vnd.dspaudiences`` and the answer speaks
            ``vnd.dspaudiencesresponse``: two names, not one.
        """
        media_type = 'application/vnd.dspaudiences.v' + version + '+json'
        accept = 'application/vnd.dspaudiencesresponse.v' + version + '+json'
        headers = {'Accept': accept, 'Content-Type': media_type}
        body = Utils.convert_body(kwargs.pop('body'), False)
        kwargs['advertiserId'] = advertiserId
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)
