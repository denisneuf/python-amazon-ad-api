from ad_api.base import Client, sp_endpoint, ApiResponse, Utils


class BuyerSeats(Client):
    # Contract declares AccountId and the Manager variant
    # Amazon-Ads-Manager-AccountId; marked with the canonical
    # Manager header the client sends.
    @sp_endpoint('/adsApi/v1/buyerSeats', method='GET', headers=['Amazon-Ads-AccountId', 'Amazon-Advertising-API-Manager-Account'])
    def list_buyer_seats(self, **kwargs) -> ApiResponse:
        r"""
        list_buyer_seats() -> ApiResponse

        Amazon Ads API v1 - List Buyer Seat (operationId: ListBuyerSeat)
        """
        schema_version = 'application/json'
        headers = {"Accept": schema_version, "Content-Type": schema_version}
        account_id = kwargs.pop('account_id', None)
        if account_id:
            headers["Amazon-Ads-AccountId"] = account_id
        return self._request(kwargs.pop('path'), params=kwargs, headers=headers)

    @sp_endpoint('/adsApi/v1/create/buyerSeats', method='POST', headers=['Amazon-Ads-AccountId', 'Amazon-Advertising-API-Manager-Account'])
    def create_buyer_seats(self, **kwargs) -> ApiResponse:
        r"""
        create_buyer_seats(body: dict) -> ApiResponse

        Amazon Ads API v1 - Create Buyer Seat (operationId: CreateBuyerSeat)
        """
        schema_version = 'application/json'
        headers = {"Accept": schema_version, "Content-Type": schema_version}
        account_id = kwargs.pop('account_id', None)
        if account_id:
            headers["Amazon-Ads-AccountId"] = account_id
        return self._request(kwargs.pop('path'), data=Utils.convert_body(kwargs.pop('body'), False), params=kwargs, headers=headers)
