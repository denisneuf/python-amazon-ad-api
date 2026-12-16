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

    Creates and updates deals. Separate from Deals performance/exchanges (read-only).
    Uses ``application/vnd.dspDealResource.v{version}+json`` media type.
    Requires ``Amazon-Advertising-API-ClientId``; ``Scope`` and ``AccountId`` optional.
    Create returns **201**; Update returns **200** with no body.
    """

    @sp_endpoint('/dsp/inventory/deals', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def create_deal(self, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Creates a deal.

        Request Body [Required]
            Media type: ``application/vnd.dspDealResource.v{version}+json``
            | **name** (str): Deal name. [required]
            | **sellerId** (str): Seller identifier. [required]
            | **flightStartDate** (str): ISO 8601 start date. [required]
            | **flightEndDate** (str): ISO 8601 end date. [required]
            | **budget** (object): Budget configuration. [required]
            |   **amount** (float), **currency** (str), **type** (str): ``LIFETIME``, ``DAILY``.
            | **targeting** (object): Targeting criteria. [required]
            | **creativeIds** (list[str]): Array of creative IDs. [required]
            | **dealType** (str): Deal type. Enum: ``PROGRAMMATIC_GUARANTEED``, ``PREFERRED_DEAL``. [required]
            | **rate** (object): Rate details (amount, currency, type). [required]
            | **priority** (int): Priority level. [optional]
            | **frequencyCap** (object): Frequency capping settings. [optional]

        Keyword Args

        - ``version`` (str): the version in the media type, ``1``. [optional]
        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, **201 created**.
            Response schema: ``DealCreateResponse``.
            | **dealId** (str): Created deal identifier.
            | **status** (str): Deal status (e.g., ``DRAFT``).
            | **createdAt** (str): ISO 8601 creation timestamp.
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
            | **dealId** (str): The deal identifier. [required]

        Request Body [Required]
            Media type: ``application/vnd.dspDealResource.v{version}+json``
            | **name** (str): Deal name. [optional]
            | **flightStartDate** (str): ISO 8601 start date. [optional]
            | **flightEndDate** (str): ISO 8601 end date. [optional]
            | **budget** (object): Budget configuration. [optional]
            |   **amount** (float), **currency** (str), **type** (str): ``LIFETIME``, ``DAILY``.
            | **targeting** (object): Targeting criteria. [optional]
            | **creativeIds** (list[str]): Array of creative IDs. [optional]
            | **rate** (object): Rate details (amount, currency, type). [optional]
            | **priority** (int): Priority level. [optional]
            | **frequencyCap** (object): Frequency capping settings. [optional]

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