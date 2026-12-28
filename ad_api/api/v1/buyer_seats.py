from ad_api.base import Client, sp_endpoint, ApiResponse, Utils


class BuyerSeats(Client):
    r"""
    BuyerSeats(account='default', marketplace: Marketplaces = Marketplaces.EU, credentials=None, debug=False)

    Amazon Ads API v1 - unified BuyerSeats endpoints

    The v1 API is not split by product: calls go to the same
    ``/adsApi/v1/...`` resource family. See each method for the
    request body, headers and permissions its contract declares.
    """

    # Contract declares AccountId and the Manager variant
    # Amazon-Ads-Manager-AccountId; marked with the canonical
    # Manager header the client sends.
    @sp_endpoint('/adsApi/v1/buyerSeats', method='GET', headers=['Amazon-Ads-AccountId', 'Amazon-Advertising-API-Manager-Account'])
    def list_buyer_seats(self, **kwargs) -> ApiResponse:
        r"""
        list_buyer_seats() -> ApiResponse

        Amazon Ads API v1 - List Buyer Seat (operationId: ListBuyerSeat)

        List buyer seats

        Query parameters
            | **adProduct** (AdProduct) : [optional] Enum [ AMAZON_DSP ]
            | **buyerSeatType** (BuyerSeatType) : [optional] Enum [ DEAL_CREATION, SPEND_TRACKING ]
            | **exchangeId** (string) : [optional]
            | **nextToken** (string) : [optional]
            | **maxResults** (int) : [optional] default 50; range 1..200; int32

        Request Body
            No request body.

        Returns
            ApiResponse (200)

            | **buyerSeats** (list<BuyerSeat>) : [optional] 0..200 items
                | **adProduct** (AdProduct) : [optional] Enum [ AMAZON_DSP ]
                | **buyerSeatId** (string) : [required] The buyer seat identifier; format varies by exchange but typically alphanumeric (e.g., 'AMZA123').
                | **exchangeId** (string) : [optional] The exchange where this buyer seat is registered and through which bids are submitted.
                | **seatType** (BuyerSeatType) : [required] Enum [ DEAL_CREATION, SPEND_TRACKING ]
            | **nextToken** (string) : [optional]

        Headers
            | **Amazon-Ads-AccountId** (string) : [optional] The identifier of an Amazon Ads Advertiser Account.
            | **Amazon-Ads-ClientId** (string) : [required] The identifier of a client associated with a 'Login with Amazon' account.
            | **Amazon-Ads-Manager-AccountId** (string) : [optional] The identifier of an Amazon Ads Manager Account.

        Requires one of these permissions:
            campaign_view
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

        Create buyer seats for advertisers

        Request Body [Required]
            | **buyerSeats** (list<BuyerSeatCreate>) : [required] 1..10 items
                | **adProduct** (AdProduct) : [optional] Enum [ AMAZON_DSP ]
                | **exchangeId** (string) : [optional] The exchange where this buyer seat is registered and through which bids are submitted.
                | **seatType** (BuyerSeatType) : [required] Enum [ DEAL_CREATION, SPEND_TRACKING ]

        Returns
            ApiResponse (207)

            | **error** (list<ErrorsIndex>) : [optional] 0..10 items
            | **success** (list<BuyerSeatMultiStatusSuccess>) : [optional] 0..10 items
                | **buyerSeat** (BuyerSeat) : [required]
                    | **adProduct** (AdProduct) : [optional] Enum [ AMAZON_DSP ]
                    | **buyerSeatId** (string) : [required] The buyer seat identifier; format varies by exchange but typically alphanumeric (e.g., 'AMZA123').
                    | **exchangeId** (string) : [optional] The exchange where this buyer seat is registered and through which bids are submitted.
                    | **seatType** (BuyerSeatType) : [required] Enum [ DEAL_CREATION, SPEND_TRACKING ]
                | **index** (int) : [required] range 0..9; int32

            207 MultiStatus: inspect ``error`` and ``success`` in the payload
            to know which items succeeded and which failed.

        Headers
            | **Amazon-Ads-AccountId** (string) : [optional] The identifier of an Amazon Ads Advertiser Account.
            | **Amazon-Ads-ClientId** (string) : [required] The identifier of a client associated with a 'Login with Amazon' account.
            | **Amazon-Ads-Manager-AccountId** (string) : [optional] The identifier of an Amazon Ads Manager Account.

        Requires one of these permissions:
            campaign_view
        """
        schema_version = 'application/json'
        headers = {"Accept": schema_version, "Content-Type": schema_version}
        account_id = kwargs.pop('account_id', None)
        if account_id:
            headers["Amazon-Ads-AccountId"] = account_id
        return self._request(kwargs.pop('path'), data=Utils.convert_body(kwargs.pop('body'), False), params=kwargs, headers=headers)
