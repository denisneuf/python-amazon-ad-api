"""Deals management /dsp/inventory/deals.

Contract: D16GDspApiDeals 3.0, the *Deals management* child of *Deal management*:
the two routes that write a deal. **Not the same contract as *Deals performance
and exchanges***, which is a different family with eight read routes.

``vnd.dspDealResource`` both ways, version in whole.

``Amazon-Advertising-API-ClientId`` is required; ``Scope`` and ``AccountId`` are
optional.

**The create answers 201; the update answers 200 with no body.**
"""

from ad_api.base import Client, sp_endpoint, fill_query_params, ApiResponse, Utils


class DspDealsManagement(Client):
    r"""Deals management - /dsp/inventory/deals

    Documentation: https://advertising.amazon.com/API/docs/en-us/deals-management
    """

    @sp_endpoint('/dsp/inventory/deals', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def create_deal(self, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Creates a deal.

        Keyword Args

        - ``version`` (str): the version in the media type, ``1``. [optional]
        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, **201 created**.
        """
        media_type = 'application/vnd.dspDealResource.v' + version + '+json'
        headers = {'Accept': media_type, 'Content-Type': media_type}
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/inventory/deals/{}', method='PUT',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def update_deal(self, dealId, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Updates a deal.

        Path Parameters

        - ``dealId`` (str): the deal. [required]

        Keyword Args

        - ``version`` (str): the version in the media type, ``1``. [optional]
        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, ``200``, with **no body**.
        """
        media_type = 'application/vnd.dspDealResource.v' + version + '+json'
        headers = {'Accept': media_type, 'Content-Type': media_type}
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path'), dealId),
                             data=body, params=kwargs, headers=headers)
