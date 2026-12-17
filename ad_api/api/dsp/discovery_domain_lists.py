"""Discovery - Domain Lists /dsp/v1/domainLists/list.

Contract: Discovery - Domain Lists - V1 3.0. One read route, plain
``application/json``.

``ClientId`` and ``Scope`` are required; ``Amazon-Ads-AccountId`` is optional.

"""

from ad_api.base import Client, sp_endpoint, fill_query_params, ApiResponse, Utils


class DspDiscoveryDomainLists(Client):
    r"""Discovery - Domain Lists - /dsp/v1/domainLists

    Documentation: https://advertising.amazon.com/API/docs/en-us/dsp-discovery-domain-lists
    """

    @sp_endpoint('/dsp/v1/domainLists/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def list_domain_lists(self, **kwargs) -> ApiResponse:
        r"""
        Lists the domain lists a campaign can target. Read only.

        Operation ID: ``listDomainListsV1``

        Request Body (application/json, optional)
            Filter object for pagination and search.

            - **maxResults** (int): Page size. [optional]
            - **nextToken** (str): Pagination token from previous response. [optional]

        Query Parameters
            None.

        Headers
            Amazon-Advertising-API-Scope (str, required): Profile identifier.
            Amazon-Ads-AccountId (str, required): Advertiser account identifier.
            Content-Type: application/json (set automatically)
            Accept: application/json (set automatically)

        Returns
            ApiResponse: ``200`` with DomainListsListResponse.

            - **domainLists** (list): Array of domain list objects.

              Each domain list object:

              - **domainListId** (str): Domain list identifier.
              - **name** (str): Domain list name.
              - **domainCount** (int): Number of domains in the list.

            - **nextToken** (str): Pagination token for next page.
            - **totalResults** (int): Total matching results.

        Error responses: ``400``, ``401``, ``403``, ``429``, ``500`` as application/json Error object.
        """
        headers = {
            'Accept': 'application/json',
            'Content-Type': 'application/json'
        }
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)
