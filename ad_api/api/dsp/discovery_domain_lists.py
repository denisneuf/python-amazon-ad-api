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

        Request Body [Optional]
            Plain ``application/json`` filter object.
            | **maxResults** (int): Page size. [optional]
            | **nextToken** (str): Pagination token from previous response. [optional]

        Keyword Args

        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, ``200``, with the lists.
            Response schema: ``DomainListsListResponse``.
            | **domainLists** (list): Array of domain list objects.
            |   Each: **domainListId** (str), **name** (str), **domainCount** (int).
            | **nextToken** (str): Pagination token.
            | **totalResults** (int): Total matching results.
        """
        headers = {'Accept': 'application/json'}
        headers['Content-Type'] = 'application/json'
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)
