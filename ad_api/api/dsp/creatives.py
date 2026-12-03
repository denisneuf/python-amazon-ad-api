"""Creative management /sd/creatives.

Contract: Creative Management 3.0, the *Creative management* entry of Amazon DSP.
Five operations over five paths, all plain ``application/json``: no version.

**The paths are ``/sd/creatives``**, not ``/dsp/``: the contract reuses the
Sponsored Display resource, so a URL check here must look at the verb and the
path, not at the product name.

Only ``ClientId`` and ``Scope`` are declared. There is no account id header, and
``Scope`` is required.

207 on the create and the update; 200 on the two reads and the preview.
"""

from ad_api.base import Client, sp_endpoint, fill_query_params, ApiResponse, Utils


class DspCreatives(Client):
    r"""Creative management - /sd/creatives

    Documentation: https://advertising.amazon.com/API/docs/en-us/dsp-ad-creative
    """

    @sp_endpoint('/sd/creatives', method='GET',
                 headers=['Amazon-Advertising-API-Scope'])
    def list_creatives(self, **kwargs) -> ApiResponse:
        r"""
        Lists the creatives of the account. Read only.

        Query Params

        - ``startIndex``, ``count``, ``adGroupIdFilter``, ``creativeIdFilter``,
          ``moderationStatusFilter``. [optional]

        Keyword Args

        Returns
            ApiResponse, ``200``, with the creatives.
        """
        headers = {'Accept': 'application/json'}
        return self._request(kwargs.pop('path'),
                             params=kwargs, headers=headers)

    @sp_endpoint('/sd/creatives', method='POST',
                 headers=['Amazon-Advertising-API-Scope'])
    def create_creatives(self, **kwargs) -> ApiResponse:
        r"""
        Creates creatives.

        Keyword Args

        Returns
            ApiResponse, **207** multi-status, one per creative.
        """
        headers = {'Accept': 'application/json'}
        headers['Content-Type'] = 'application/json'
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/sd/creatives', method='PUT',
                 headers=['Amazon-Advertising-API-Scope'])
    def update_creatives(self, **kwargs) -> ApiResponse:
        r"""
        Updates creatives in bulk.

        Keyword Args

        Returns
            ApiResponse, **207** multi-status.
        """
        headers = {'Accept': 'application/json'}
        headers['Content-Type'] = 'application/json'
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/sd/creatives/preview', method='POST',
                 headers=['Amazon-Advertising-API-Scope'])
    def preview_creative(self, **kwargs) -> ApiResponse:
        r"""
        Renders a preview of a creative.

        Keyword Args

        Returns
            ApiResponse, ``200``, with the preview.
        """
        headers = {'Accept': 'application/json'}
        headers['Content-Type'] = 'application/json'
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/sd/moderation/creatives', method='GET',
                 headers=['Amazon-Advertising-API-Scope'])
    def list_moderation_creatives(self, **kwargs) -> ApiResponse:
        r"""
        Lists the creatives with their moderation status. Read only.

        Query Params

        - ``language``: **required**. [required]
        - ``startIndex``, ``count``, ``adGroupIdFilter``, ``creativeIdFilter``. [optional]

        Keyword Args

        Returns
            ApiResponse, ``200``, with the moderation status.
        """
        headers = {'Accept': 'application/json'}
        return self._request(kwargs.pop('path'),
                             params=kwargs, headers=headers)
