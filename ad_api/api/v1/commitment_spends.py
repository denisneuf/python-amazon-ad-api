from ad_api.base import Client, sp_endpoint, ApiResponse, Utils


class CommitmentSpends(Client):
    r"""
    CommitmentSpends(account='default', marketplace: Marketplaces = Marketplaces.EU, credentials=None, debug=False)

    Amazon Ads API v1 - unified CommitmentSpends endpoints

    The v1 API is not split by product: calls go to the same
    ``/adsApi/v1/...`` resource family. See each method for the
    request body, headers and permissions its contract declares.
    """

    @sp_endpoint('/adsApi/v1/retrieve/commitmentSpends', method='POST', headers=['Amazon-Ads-AccountId', 'Amazon-Advertising-API-Scope'])
    def retrieve_commitment_spends(self, **kwargs) -> ApiResponse:
        r"""
        retrieve_commitment_spends(body: dict) -> ApiResponse

        Amazon Ads API v1 - Retrieve Commitment Spend (operationId: RetrieveCommitmentSpend)

        Retrieve commitment spend

        Request Body [Required]
            | **commitmentIds** (list<CommitmentSpendIdentifier>) : [required] 1..1 items
                | **commitmentId** (string) : [required] Commitment ID associated with the commitment.
                | **spendDimension** (SpendDimension) : [optional] oneOf **advertiserAccountId** (string) : Identifier for an advertising account. | oneOf **campaignId** (string) : Identifier for campaign entity | oneOf **dealId** (string) : Identifier for deal entity

        Returns
            ApiResponse (207)

            | **error** (list<ErrorsIndex>) : [optional] 0..1 items
            | **success** (list<CommitmentSpendMultiStatusSuccess>) : [optional] 0..1 items
                | **commitmentSpend** (CommitmentSpend) : [required]
                    | **accruedSpendValue** (float) : [optional] Actual accrual spend amount in commitment currency.
                    | **accruedToDateTime** (string) : [required] Timestamp for accrual spend.
                    | **commitmentId** (CommitmentSpendIdentifier) : [required]
                        | **commitmentId** (string) : [required] Commitment ID associated with the commitment.
                        | **spendDimension** (SpendDimension) : [optional] oneOf **advertiserAccountId** (string) : Identifier for an advertising account. | oneOf **campaignId** (string) : Identifier for campaign entity | oneOf **dealId** (string) : Identifier for deal entity
                    | **currencyCode** (CurrencyCode) : [required] Enum [ AED, AUD, BRL, CAD, DKK, EUR, GBP, INR, JPY, MXN, NOK, NZD, SAR, SEK, SGD, TRY, USD ]
                    | **projectedSpendValue** (float) : [optional] Projected spend amount in commitment currency.
                    | **spendAtRiskValue** (float) : [optional] Spend at risk amount in commitment currency.
                    | **spendDimensionType** (SpendDimensionType) : [required] Enum [ ADVERTISER, CAMPAIGN, COMMITMENT, DEAL ]
                | **index** (int) : [required]

            207 MultiStatus: inspect ``error`` and ``success`` in the payload
            to know which items succeeded and which failed.

        Headers
            | **Amazon-Ads-ClientId** (string) : [required] The identifier of a client associated with a 'Login with Amazon' account.

        Requires one of these permissions:
            []
        """
        schema_version = 'application/json'
        headers = {"Accept": schema_version, "Content-Type": schema_version}
        account_id = kwargs.pop('account_id', None)
        if account_id:
            headers["Amazon-Ads-AccountId"] = account_id
        return self._request(kwargs.pop('path'), data=Utils.convert_body(kwargs.pop('body'), False), params=kwargs, headers=headers)
