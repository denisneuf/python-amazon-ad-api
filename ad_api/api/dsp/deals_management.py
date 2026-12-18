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

        **version** (str): Media type version (default: "1") [optional]

        **selector** (str): ``profile_id`` or ``account_id`` [optional]

        Request Body [Required]
            Media type: ``application/vnd.dspDealResource.v{version}+json``

            Deal resource payload.

            .. list-table::
               :header-rows: 1
               :widths: 25 20 10 45

               * - Field
                 - Type
                 - Required
                 - Description
               * - **name**
                 - str
                 - **Yes**
                 - Deal name.
               * - **sellerId**
                 - str
                 - **Yes**
                 - Seller identifier.
               * - **flightStartDate**
                 - str
                 - **Yes**
                 - ISO 8601 start date.
               * - **flightEndDate**
                 - str
                 - **Yes**
                 - ISO 8601 end date.
               * - **budget**
                 - object
                 - **Yes**
                 - Budget configuration.
               * - **budget.amount**
                 - float
                 - **Yes**
                 - Budget amount.
               * - **budget.currency**
                 - str
                 - **Yes**
                 - Currency code.
               * - **budget.type**
                 - str
                 - **Yes**
                 - Budget type: LIFETIME or DAILY.
               * - **targeting**
                 - object
                 - **Yes**
                 - Targeting criteria.
               * - **creativeIds**
                 - list[str]
                 - **Yes**
                 - Array of creative IDs.
               * - **dealType**
                 - str
                 - **Yes**
                 - Deal type: PROGRAMMATIC_GUARANTEED or PREFERRED_DEAL.
               * - **rate**
                 - object
                 - **Yes**
                 - Rate details (amount, currency, type).
               * - **priority**
                 - int
                 - No
                 - Priority level.
               * - **frequencyCap**
                 - object
                 - No
                 - Frequency capping settings.

        Headers

        - **Amazon-Advertising-API-Scope** (str, required): Profile identifier.
        - **Amazon-Ads-AccountId** (str, required): Account identifier.
        - **Content-Type**: application/vnd.dspDealResource.v{version}+json (set automatically)
        - **Accept**: application/vnd.dspDealResource.v{version}+json (set automatically)

        Returns

        ApiResponse: **201 Created** with DealCreateResponse.

        .. list-table::
           :header-rows: 1
           :widths: 25 20 55

           * - Field
             - Type
             - Description
           * - **dealId**
             - str
             - Created deal identifier.
           * - **status**
             - str
             - Deal status (e.g., DRAFT).
           * - **createdAt**
             - str
             - ISO 8601 creation timestamp.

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

        **dealId** (str): The deal identifier (path parameter, required)

        **version** (str): Media type version (default: "1") [optional]

        **selector** (str): ``profile_id`` or ``account_id`` [optional]

        Request Body [Required]
            Media type: ``application/vnd.dspDealResource.v{version}+json``

            Deal resource payload (partial update supported).

            .. list-table::
               :header-rows: 1
               :widths: 25 20 10 45

               * - Field
                 - Type
                 - Required
                 - Description
               * - **name**
                 - str
                 - No
                 - Deal name.
               * - **flightStartDate**
                 - str
                 - No
                 - ISO 8601 start date.
               * - **flightEndDate**
                 - str
                 - No
                 - ISO 8601 end date.
               * - **budget**
                 - object
                 - No
                 - Budget configuration.
               * - **budget.amount**
                 - float
                 - No
                 - Budget amount.
               * - **budget.currency**
                 - str
                 - No
                 - Currency code.
               * - **budget.type**
                 - str
                 - No
                 - Budget type: LIFETIME or DAILY.
               * - **targeting**
                 - object
                 - No
                 - Targeting criteria.
               * - **creativeIds**
                 - list[str]
                 - No
                 - Array of creative IDs.
               * - **rate**
                 - object
                 - No
                 - Rate details (amount, currency, type).
               * - **priority**
                 - int
                 - No
                 - Priority level.
               * - **frequencyCap**
                 - object
                 - No
                 - Frequency capping settings.

        Headers

        - **Amazon-Advertising-API-Scope** (str, required): Profile identifier.
        - **Amazon-Ads-AccountId** (str, required): Account identifier.
        - **Content-Type**: application/vnd.dspDealResource.v{version}+json (set automatically)
        - **Accept**: application/vnd.dspDealResource.v{version}+json (set automatically)

        Returns

        ApiResponse: ``200`` with **no body**.

        Error responses: ``400``, ``401``, ``403``, ``404``, ``429``, ``500`` as application/json Error object.
        """
        media_type = 'application/vnd.dspDealResource.v' + version + '+json'
        headers = {'Accept': media_type, 'Content-Type': media_type}
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path'), dealId),
                             data=body, params=kwargs, headers=headers)