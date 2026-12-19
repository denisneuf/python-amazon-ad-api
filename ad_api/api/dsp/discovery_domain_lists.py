"""Discovery - Domain Lists /dsp/v1/domainLists/list.

Contract: Discovery - Domain Lists - V1 3.0. One read route, plain
``application/json``.

``Amazon-Advertising-API-ClientId`` and ``Amazon-Advertising-API-Scope`` are
required; ``Amazon-Ads-AccountId`` is optional.

Success code: **200**.
"""

from ad_api.base import Client, sp_endpoint, fill_query_params, ApiResponse, Utils


class DspDiscoveryDomainLists(Client):
    r"""Discovery - Domain Lists - /dsp/v1/domainLists

    Documentation: https://advertising.amazon.com/API/docs/en-us/dsp-discovery-domain-lists

    Discovers domain lists for DSP campaigns. Single POST route with plain
    ``application/json``. Requires ``ClientId`` and ``Scope``; ``AccountId``
    optional. ``selector`` chooses ``profile_id`` | ``account_id``. Reads: **200**.
    """

    @sp_endpoint('/dsp/v1/domainLists/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def list_domain_lists(self, **kwargs) -> ApiResponse:
        r"""
        Lists the domain lists a campaign can target. Read only.

        **selector** (str): ``profile_id`` or ``account_id`` [optional]

        Request Body [Optional]
            Media type: ``application/json``

            .. list-table::
               :header-rows: 1
               :widths: 30 20 10 40

               * - Field
                 - Type
                 - Required
                 - Description
               * - **maxResults**
                 - int
                 - No
                 - Page size.
               * - **nextToken**
                 - str
                 - No
                 - Pagination token from previous response.

        Headers

        - **Amazon-Advertising-API-ClientId** (str, required): Client identifier.
        - **Amazon-Advertising-API-Scope** (str, required): Profile identifier.
        - **Amazon-Ads-AccountId** (str, optional): Advertiser account identifier.
        - **Content-Type**: application/json (set automatically)
        - **Accept**: application/json (set automatically)

        Returns

        ApiResponse: ``200`` with DomainListsListResponse.

        .. list-table::
           :header-rows: 1
           :widths: 30 20 50

           * - Field
             - Type
             - Description
           * - **domainLists**
             - list
             - Array of domain list objects.
           * - **domainLists[].domainListId**
             - str
             - Domain list identifier.
           * - **domainLists[].name**
             - str
             - Domain list name.
           * - **domainLists[].domainCount**
             - int
             - Number of domains in the list.
           * - **nextToken**
             - str
             - Pagination token for next page.
           * - **totalResults**
             - int
             - Total matching results.

        Error responses: ``400``, ``401``, ``403``, ``429``, ``500`` as application/json Error object.
        """
        headers = {'Accept': 'application/json',
                   'Content-Type': 'application/json'}
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path')),
                             data=body, params=kwargs, headers=headers)