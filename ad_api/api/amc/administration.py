from ad_api.base import Client, sp_endpoint, fill_query_params, ApiResponse


class Administration(Client):
    r"""
    Administration(account='default', marketplace: Marketplaces = Marketplaces.EU, credentials=None, debug=False)

    Amazon Marketing Cloud - Administration

    Endpoints under ``/amc/...`` for managing AMC accounts and instances.

    All endpoints require the ``Amazon-Advertising-API-ClientId`` header
    (sent automatically from ``client_id`` in credentials).

    No identity headers (Scope/AccountId/ManagerAccount) are required.
    """

    @sp_endpoint('/amc/accounts', method='GET', headers=[])
    def list_accounts(self, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        list_accounts(next_token: str = None) -> ApiResponse

        Get a list of AMC Accounts (operationId: AmcpLinkListAmcAccounts)

        Query Parameters
            | **nextToken** (string) [optional] Token to retrieve subsequent page of results

        Headers
            | **Amazon-Advertising-API-ClientId** (string) [required] Sent from credentials

        Returns
            ApiResponse
                | **amcAccounts** (array)
                    | **amcAccountId** (string)
                    | **amcInstanceId** (string)
                    | **instanceName** (string)
                    | **region** (string)
                    | **status** (string)
                    | **createdTime** (string)
                    | **updatedTime** (string)
                | **nextToken** (string)

        """
        schema_version = f'application/vnd.amcaudiencesconnections.v{version}+json'
        headers = {'Accept': schema_version}
        params = dict(kwargs)
        return self._request(kwargs.pop('path'), params=kwargs, headers=headers)
