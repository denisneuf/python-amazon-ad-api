from ad_api.base import Client, sp_endpoint, ApiResponse, Utils, fill_query_params


class AdsDataManager(Client):
    """ ​ """

    @sp_endpoint('/adm/audiences', method='GET',
                 headers=['Amazon-Ads-AccountId'])
    def list_audience_datasets(self, **kwargs) -> ApiResponse:
        r"""
        list_audience_datasets(selector=None, nextToken=None, limit=None) -> ApiResponse

        Lists all Audience DataSets. Read only.

        Requires one of these permissions, per the identity used:
            manager    MasterAccount_Manager, ManagerAccount_Dev,
                       ads_data_manager_view, ads_data_manager_edit,
                       MasterAccount_Viewer
            advertiser audiences_edit, audiences_view, ads_data_manager_edit,
                       ads_data_manager_view, event_manager_edit,
                       event_manager_view

        Kwargs:

        **selector**: *string* [optional] 'account_id'
            | Only Amazon-Ads-AccountId is declared, so it is the one sent when
            | no selector is given. This family answers 401 to
            | Amazon-Advertising-API-Scope and to
            | Amazon-Advertising-API-Manager-Account; only the advertiser id is
            | accepted through the headers the client already knows.

        **nextToken**: *string* (query)

        **limit**: *integer* (query)

        Returns ApiResponse

            | **dataSets**: *list*
            | **nextToken**: *string*
        """
        return self._request(kwargs.pop('path'), params=kwargs)

    @sp_endpoint('/adm/audiences/{}', method='GET',
                 headers=['Amazon-Ads-AccountId'])
    def get_audience_dataset(self, dataSetId, **kwargs) -> ApiResponse:
        r"""
        get_audience_dataset(dataSetId, selector=None) -> ApiResponse

        Gets one Audience DataSet. Read only.

        path **dataSetId**: *string* | Required.

        Kwargs:

        **selector**: *string* [optional] 'account_id'

        Returns ApiResponse

            | **dataSetId**, **name**, **clientName**, **countryCode**,
            | **createdBy**, **dateCreated**, **dataSetType**,
            | **lastModified**, **lastModifiedBy**, **schema** (list),
            | **description**, **idRetention**, **metadata**, **partitionedBy**,
            | **teeEnabled**
        """
        return self._request(fill_query_params(kwargs.pop('path'), dataSetId), params=kwargs)

    @sp_endpoint('/adm/terms', method='GET',
                 headers=['Amazon-Ads-AccountId'])
    def get_terms(self, **kwargs) -> ApiResponse:
        r"""
        get_terms(selector=None) -> ApiResponse

        Gets the Customer's Ads Data Manager Terms and Conditions. Read only.

        Kwargs:

        **selector**: *string* [optional] 'account_id'

        Returns ApiResponse

            | **hasAccepted**: *boolean* [required]
            | **agreementToken**: *string*  the token set_terms_acceptance needs
            | **agreementContent**: *string*  the agreement, as HTML
        """
        return self._request(kwargs.pop('path'), params=kwargs)

    @sp_endpoint('/adm/terms', method='PATCH',
                 headers=['Amazon-Ads-AccountId'])
    def set_terms_acceptance(self, **kwargs) -> ApiResponse:
        r"""
        set_terms_acceptance(body, selector=None) -> ApiResponse

        Sets the Customer's Ads Data Manager Terms and Conditions acceptance.
        This is a legal acceptance on the account; nothing calls it for you.

        Kwargs:

        **selector**: *string* [optional] 'account_id'

        **body**: *dict or str* (data) REQUIRED
            | {
            |   "agreementToken": "string",   [required] from get_terms
            |   "hasAccepted": true            [required]
            | }

        Returns ApiResponse
            204 No Content on success.
        """
        body = kwargs.pop('body')
        return self._request(kwargs.pop('path'), data=Utils.convert_body(body, False), params=kwargs)
