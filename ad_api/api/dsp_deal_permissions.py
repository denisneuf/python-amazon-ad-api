"""Deal advertiser permissions /dsp/inventory/deals/{dealId}/advertiserPermissions.

Contract: Deal Advertiser Permissions 3.0. Eight operations over seven paths,
all scoped to one deal.

**Four success codes:** ``201`` on the create, ``207`` on the two bulk writes,
``200`` on the reads, and ``200`` **with no body** on the two DELETEs.

``ClientId`` and ``Scope`` are required, and **there is no account id header**.
The media types have capital letters: ``dspDealAdvertiserPermissionsResource``.
"""

from ad_api.base import Client, sp_endpoint, fill_query_params, ApiResponse, Utils


class DspDealAdvertiserPermissions(Client):
    r"""Deal advertiser permissions - /dsp/inventory/deals/{dealId}/advertiserPermissions

    Documentation: https://advertising.amazon.com/API/docs/en-us/deal-advertiser-permissions
    """

    @sp_endpoint('/dsp/inventory/deals/{}/advertiserPermissions', method='GET',
                 headers=['Amazon-Advertising-API-Scope'])
    def get_permissions(self, dealId, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Reads the advertiser permissions of a deal. Read only.

        Keyword Args

        - ``version`` (str): the version in the media type, ``1``. [optional]

        Returns
            ApiResponse, ``200``, with the permissions.
        """
        media_type = 'application/vnd.dspDealAdvertiserPermissionsResource.v' + version + '+json'
        headers = {'Accept': media_type}
        return self._request(fill_query_params(kwargs.pop('path'), dealId),
                             params=kwargs, headers=headers)

    @sp_endpoint('/dsp/inventory/deals/{}/advertiserPermissions', method='POST',
                 headers=['Amazon-Advertising-API-Scope'])
    def create_permissions(self, dealId, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Grants advertiser permissions on a deal. Answers 201 with no body.

        Keyword Args

        - ``version`` (str): the version in the media type, ``1``. [optional]

        Returns
            ApiResponse, **201 created**, with **no body**.
        """
        media_type = 'application/vnd.dspDealAdvertiserPermissionsResource.v' + version + '+json'
        headers = {'Accept': media_type}
        headers['Content-Type'] = media_type
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path'), dealId),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/inventory/deals/{}/advertiserPermissions', method='DELETE',
                 headers=['Amazon-Advertising-API-Scope'])
    def delete_permissions(self, dealId, **kwargs) -> ApiResponse:
        r"""
        Removes the advertiser permissions of a deal.

        Keyword Args

        Returns
            ApiResponse, ``200``, with **no body**.
        """
        headers = {'Accept': 'application/json'}
        return self._request(fill_query_params(kwargs.pop('path'), dealId),
                             params=kwargs, headers=headers)

    @sp_endpoint('/dsp/inventory/deals/{}/advertiserPermissions/advertiserList', method='GET',
                 headers=['Amazon-Advertising-API-Scope'])
    def list_deal_advertisers(self, dealId, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Lists the advertisers permitted on a deal. Read only.

        Query Params

        - ``pageSize``, ``nextToken``. [optional]

        Keyword Args

        - ``version`` (str): the version in the media type, ``1``. [optional]

        Returns
            ApiResponse, ``200``, with the advertisers.
        """
        media_type = 'application/vnd.dspAdvertiserListResource.v' + version + '+json'
        headers = {'Accept': media_type}
        return self._request(fill_query_params(kwargs.pop('path'), dealId),
                             params=kwargs, headers=headers)

    @sp_endpoint('/dsp/inventory/deals/{}/advertiserPermissions/advertiserList', method='PUT',
                 headers=['Amazon-Advertising-API-Scope'])
    def update_deal_advertisers(self, dealId, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Replaces the advertiser list of a deal.

        Keyword Args

        - ``version`` (str): the version in the media type, ``1``. [optional]

        Returns
            ApiResponse, **207** multi-status.
        """
        media_type = 'application/vnd.dspAdvertiserListResource.v' + version + '+json'
        headers = {'Accept': media_type}
        headers['Content-Type'] = media_type
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path'), dealId),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/inventory/deals/{}/advertiserPermissions/recommendedAdvertiser/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope'])
    def list_recommended_advertisers(self, dealId, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Lists the advertisers Amazon recommends for a deal. Read only.

        Keyword Args

        - ``version`` (str): the version in the media type, ``1``. [optional]

        Returns
            ApiResponse, ``200``, with the recommendations.
        """
        media_type = 'application/vnd.dspDealRecommendedAdvertiser.v' + version + '+json'
        headers = {'Accept': media_type}
        headers['Content-Type'] = media_type
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path'), dealId),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/inventory/deals/{}/advertiserPermissions/recommendedAdvertisers', method='PUT',
                 headers=['Amazon-Advertising-API-Scope'])
    def update_recommended_advertisers(self, dealId, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Applies recommended advertisers to a deal.

        Keyword Args

        - ``version`` (str): the version in the media type, ``1``. [optional]

        Returns
            ApiResponse, **207** multi-status.
        """
        media_type = 'application/vnd.dspDealRecommendedAdvertiser.v' + version + '+json'
        headers = {'Accept': media_type}
        headers['Content-Type'] = media_type
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path'), dealId),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/inventory/deals/{}/advertiserPermissions/recommendedAdvertisers', method='DELETE',
                 headers=['Amazon-Advertising-API-Scope'])
    def delete_recommended_advertisers(self, dealId, **kwargs) -> ApiResponse:
        r"""
        Clears the recommended advertisers of a deal.

        Keyword Args

        Returns
            ApiResponse, ``200``, with **no body**.
        """
        headers = {'Accept': 'application/json'}
        return self._request(fill_query_params(kwargs.pop('path'), dealId),
                             params=kwargs, headers=headers)
