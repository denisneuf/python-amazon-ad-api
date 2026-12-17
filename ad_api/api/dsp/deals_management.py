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

        Operation ID: ``createDeal``

        Request Body (application/vnd.dspDealResource.v{version}+json, required)
            Deal resource payload.

            - **name** (str, required): Deal name.
            - **sellerId** (str, required): Seller identifier.
            - **flightStartDate** (str, required): ISO 8601 start date.
            - **flightEndDate** (str, required): ISO 8601 end date.
            - **budget** (object, required): Budget configuration.

              - **amount** (float): Budget amount.
              - **currency** (str): Currency code.
              - **type** (str): Budget type - ``LIFETIME`` or ``DAILY``.

            - **targeting** (object, required): Targeting criteria.
            - **creativeIds** (list[str], required): Array of creative IDs.
            - **dealType** (str, required): Deal type. Enum: ``PROGRAMMATIC_GUARANTEED``, ``PREFERRED_DEAL``.
            - **rate** (object, required): Rate details (amount, currency, type).
            - **priority** (int, optional): Priority level.
            - **frequencyCap** (object, optional): Frequency capping settings.

        Query Parameters
            None.

        Headers
            Amazon-Advertising-API-Scope (str, required): Profile identifier.
            Amazon-Ads-AccountId (str, required): Account identifier.
            Content-Type: application/vnd.dspDealResource.v{version}+json (set automatically)
            Accept: application/vnd.dspDealResource.v{version}+json (set automatically)

        Keyword Args

        - **version** (str): Media type version (default: "1"). [optional]
        - **selector** (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse: **201 Created** with DealCreateResponse.

            - **dealId** (str): Created deal identifier.
            - **status** (str): Deal status (e.g., ``DRAFT``).
            - **createdAt** (str): ISO 8601 creation timestamp.

        Error responses: ``400``, ``401``, ``403``, ``429``, ``500`` as application/json Error object.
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

        Operation ID: ``updateDeal``

        Path Parameters

        - **dealId** (str, required): The deal identifier.

        Request Body (application/vnd.dspDealResource.v{version}+json, required)
            Deal resource payload (partial update supported).

            - **name** (str, optional): Deal name.
            - **flightStartDate** (str, optional): ISO 8601 start date.
            - **flightEndDate** (str, optional): ISO 8601 end date.
            - **budget** (object, optional): Budget configuration.

              - **amount** (float): Budget amount.
              - **currency** (str): Currency code.
              - **type** (str): Budget type - ``LIFETIME`` or ``DAILY``.

            - **targeting** (object, optional): Targeting criteria.
            - **creativeIds** (list[str], optional): Array of creative IDs.
            - **rate** (object, optional): Rate details (amount, currency, type).
            - **priority** (int, optional): Priority level.
            - **frequencyCap** (object, optional): Frequency capping settings.

        Query Parameters
            None.

        Headers
            Amazon-Advertising-API-Scope (str, required): Profile identifier.
            Amazon-Ads-AccountId (str, required): Account identifier.
            Content-Type: application/vnd.dspDealResource.v{version}+json (set automatically)
            Accept: application/vnd.dspDealResource.v{version}+json (set automatically)

        Keyword Args

        - **version** (str): Media type version (default: "1"). [optional]
        - **selector** (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse: ``200`` with **no body**.

        Error responses: ``400``, ``401``, ``403``, ``404``, ``429``, ``500`` as application/json Error object.
        """
        media_type = 'application/vnd.dspDealResource.v' + version + '+json'
        headers = {'Accept': media_type, 'Content-Type': media_type}
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path'), dealId),
                             data=body, params=kwargs, headers=headers)