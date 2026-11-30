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
            | Amazon-Ads-AccountId, the header the contract declares and the
            | client already sends.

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

    @sp_endpoint('/adm/audiences', method='POST',
                 headers=['Amazon-Ads-AccountId'])
    def create_audience_dataset(self, **kwargs) -> ApiResponse:
        r"""
        create_audience_dataset(body, selector=None) -> ApiResponse

        Creates an Audience DataSet. The dataset is empty until members are
        ingested into it.

        Kwargs:

        **selector**: *string* [optional] 'account_id'

        **body**: *dict or str* (data) REQUIRED
            | {
            |   "name": "string",               [required]
            |   "countryCode": "ES",            [required] ISO 3166-1 alpha-2
            |   "description": "string",
            |   "idRetention": true,
            |   "teeEnabled": false
            | }

        Returns ApiResponse

            | **dataSetId**, **name**, **countryCode**, **dataSetType**,
            | **schema**, **createdBy**, **dateCreated**, **lastModified**,
            | **partitionedBy**, **idRetention**, **teeEnabled**
        """
        body = kwargs.pop('body')
        return self._request(kwargs.pop('path'), data=Utils.convert_body(body, False),
                             params=kwargs)

    @sp_endpoint('/adm/audiences/{}/members', method='POST',
                 headers={'Content-Type': 'application/vnd.admAudiences.v1+json',
                          'Accept': 'application/vnd.admAudiences.v1+json'})
    def ingest_audiences(self, dataSetId, **kwargs) -> ApiResponse:
        r"""
        ingest_audiences(dataSetId, body, selector=None) -> ApiResponse

        Adds or removes members of one Audience DataSet. Each member carries an
        action, so a delete travels in the same request as a create.

        path **dataSetId**: *string* | Required.

        Kwargs:

        **selector**: *string* [optional] 'account_id'

        **body**: *dict or str* (data) REQUIRED
            | {
            |   "members": [                       [required]
            |     {
            |       "action": "CREATE",                    CREATE | DELETE
            |       "externalUserId": "string",
            |       "userIdentity": {...},                  hashed PII / maid
            |       "userConsent": {"consent": ..., "geo": ...}
            |     }
            |   ]
            | }
            | The endpoint uses application/vnd.admAudiences.v1+json for both
            | the request and the response.

        Returns ApiResponse

            | **ingressId**: *string*
            | **errors**: *list*
        """
        body = kwargs.pop('body')
        return self._request(fill_query_params(kwargs.pop('path'), dataSetId),
                             params=kwargs, data=Utils.convert_body(body, False))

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
    # ------------------------------------------------------------------ #
    # Data rooms                                                          #
    # ------------------------------------------------------------------ #

    @sp_endpoint('/adm/datarooms', method='GET',
                 headers=['Amazon-Ads-AccountId'])
    def get_dataroom(self, **kwargs) -> ApiResponse:
        r"""
        get_dataroom(selector=None) -> ApiResponse

        Gets the Data room assigned to the account. Read only.

        Kwargs:

        **selector**: *string* [optional] 'account_id'

        Returns ApiResponse

            | **accountId**: *string* [required]
            | **assignedToAccountId**: *string*
            | **creationDateTime**: *string* [required]
            | **region**: *string*  an AwsRegion value
        """
        return self._request(kwargs.pop('path'), params=kwargs)

    @sp_endpoint('/adm/datarooms', method='POST',
                 headers=['Amazon-Ads-AccountId'])
    def create_dataroom(self, **kwargs) -> ApiResponse:
        r"""
        create_dataroom(selector=None) -> ApiResponse

        Creates the Data room for the account. Nothing is sent in the body;
        the service assigns the region.

        Kwargs:

        **selector**: *string* [optional] 'account_id'

        Returns ApiResponse

            | **accountId**: *string* [required]
            | **assignedToAccountId**: *string*
            | **creationDateTime**: *string* [required]
            | **region**: *string*  an AwsRegion value
        """
        return self._request(kwargs.pop('path'), params=kwargs)

    @sp_endpoint('/adm/datarooms/metadata', method='GET',
                 headers=['Amazon-Ads-AccountId'])
    def get_dataroom_metadata(self, **kwargs) -> ApiResponse:
        r"""
        get_dataroom_metadata(selector=None) -> ApiResponse

        Gets the Data room metadata, which describes where the data lives.
        Read only.

        Kwargs:

        **selector**: *string* [optional] 'account_id'

        Returns ApiResponse
        """
        return self._request(kwargs.pop('path'), params=kwargs)

    # ------------------------------------------------------------------ #
    # Datasets                                                            #
    # ------------------------------------------------------------------ #

    @sp_endpoint('/adm/datasets/list', method='POST',
                 headers={'Content-Type': 'application/vnd.admmetrics.v1+json',
                          'Accept': 'application/vnd.admmetrics.v1+json'})
    def list_dataset_details(self, **kwargs) -> ApiResponse:
        r"""
        list_dataset_details(selector=None, search=None, order=None, nextToken=None,
                             maxResults=None, body=None) -> ApiResponse

        Lists the DataSets registered in the account. Read only.

        Kwargs:

        **selector**: *string* [optional] 'account_id'

        **search**: *string* (query)  free text over the dataset names

        **order**: *string* (query)  sort order

        **nextToken**: *string* (query)

        **maxResults**: *integer* (query)

        **body**: *dict, list or str* [optional] (data)
            | {
            |   "datasetIds": ["string"]     [optional] narrow to these ids
            | }

        Returns ApiResponse

            | **dataSets**: *list*
            | **nextToken**: *string*
        """
        body = kwargs.pop('body', None)
        return self._request(kwargs.pop('path'), params=kwargs,
                             **({'data': Utils.convert_body(body, False)}
                                if body is not None else {}))

    @sp_endpoint('/adm/datasets/{}', method='DELETE',
                 headers=['Amazon-Ads-AccountId'])
    def delete_dataset(self, dataSetId, **kwargs) -> ApiResponse:
        r"""
        delete_dataset(dataSetId, selector=None) -> ApiResponse

        Deletes a DataSet. This drops the data it holds; there is no undo.

        path **dataSetId**: *string* | Required.

        Kwargs:

        **selector**: *string* [optional] 'account_id'

        Returns ApiResponse
            204 No Content on success.
        """
        return self._request(fill_query_params(kwargs.pop('path'), dataSetId),
                             params=kwargs)

    @sp_endpoint('/adm/datasets/{}/metrics', method='GET',
                 headers=['Amazon-Ads-AccountId'])
    def get_dataset_metrics(self, dataSetId, **kwargs) -> ApiResponse:
        r"""
        get_dataset_metrics(dataSetId, selector=None) -> ApiResponse

        Gets the counters and the match rate of one DataSet. Read only.

        path **dataSetId**: *string* | Required.

        Kwargs:

        **selector**: *string* [optional] 'account_id'

        Returns ApiResponse

            | **dataSetId**, **dataSetType**, **dataSetSource**,
            | **acceptedCount**, **invalidRecordCount**,
            | **matchRecordPercentage**, **dateCreated**, **lastModified**,
            | **description**, **countryCode**, **metadata**
        """
        return self._request(fill_query_params(kwargs.pop('path'), dataSetId),
                             params=kwargs)

    @sp_endpoint('/adm/datasets/{}/metrics/aggregates', method='POST',
                 headers={'Content-Type': 'application/vnd.admmetrics.v1+json',
                          'Accept': 'application/vnd.admmetrics.v1+json'})
    def get_dataset_aggregates(self, dataSetId, **kwargs) -> ApiResponse:
        r"""
        get_dataset_aggregates(dataSetId, body, selector=None) -> ApiResponse

        Gets the time series of one DataSet between two dates. Read only.

        path **dataSetId**: *string* | Required.

        Kwargs:

        **selector**: *string* [optional] 'account_id'

        **body**: *dict or str* (data) REQUIRED
            | {
            |   "startDate": "2026-11-01",      [string]
            |   "endDate": "2026-11-30",        [string]
            |   "metrics": ["VALID"]            [optional] CONSENTED,
            |                                   RECEIVED, RESOLVED, VALID
            | }

        Returns ApiResponse

            | **metrics**: *object*  a DatasetTimeSeries
        """
        body = kwargs.pop('body')
        return self._request(fill_query_params(kwargs.pop('path'), dataSetId),
                             params=kwargs,
                             data=Utils.convert_body(body, False))

    # ------------------------------------------------------------------ #
    # Identity Deletion                                                    #
    # ------------------------------------------------------------------ #

    @sp_endpoint('/adm/identities/delete', method='POST',
                 headers=['Amazon-Ads-AccountId'])
    def delete_identities(self, **kwargs) -> ApiResponse:
        r"""
        delete_identities(body, selector=None) -> ApiResponse

        Deletes the identities an advertiser uploaded. This one cannot be
        undone; the client never calls it on its own.

        Kwargs:

        **selector**: *string* [optional] 'account_id'

        **body**: *dict or str* (data) REQUIRED
            | {
            |   "targetIdentities": [           [required] one or more
            |     {"externalUserId": "string"},          or
            |     {"identity": {...}}                     hashed PII / maid
            |   ]
            | }

        Returns ApiResponse
        """
        body = kwargs.pop('body')
        return self._request(kwargs.pop('path'), data=Utils.convert_body(body, False),
                             params=kwargs)

    # ------------------------------------------------------------------ #
    # Sharing Rules                                                        #
    # ------------------------------------------------------------------ #

    @sp_endpoint('/adm/sharingRules', method='POST',
                 headers=['Amazon-Ads-AccountId'])
    def create_sharing_rule(self, **kwargs) -> ApiResponse:
        r"""
        create_sharing_rule(body, selector=None) -> ApiResponse

        Shares one DataSet with another account or application.

        Kwargs:

        **selector**: *string* [optional] 'account_id'

        **body**: *dict or str* (data) REQUIRED
            | {
            |   "application": "AMAZON_MARKETING_CLOUD",  [required]
            |   "dataSetId": "string",                    [required]
            |   "destinationAccountId": "string",         [required]
            |   "marketplaceId": "string",                [required]
            |   "metadata": {...},                        [required]
            |   "accountEntityId": "string"               [optional]
            | }
            | ApplicationId: AMAZON_MARKETING_CLOUD, AUDIENCE_HUB,
            | DSP_AUDIENCES, EVENTS_MANAGER, GEO_LOCATIONS, PG_DEALS
            | SharingRuleMetadata: an audienceMetadata union member

        Returns ApiResponse

            | **sharingRuleId**, **status**, **application**, **dataSetId**,
            | **destinationAccountId**, **marketplaceId**, **creationTime**,
            | **activationTime**, **dataSetName**, **destinationEntityName**,
            | **revokedBy**, **revokedTime**, **metadata**
        """
        body = kwargs.pop('body')
        return self._request(kwargs.pop('path'), data=Utils.convert_body(body, False),
                             params=kwargs)

    @sp_endpoint('/adm/sharingRules/list', method='POST',
                 headers=['Amazon-Ads-AccountId'])
    def list_sharing_rules(self, **kwargs) -> ApiResponse:
        r"""
        list_sharing_rules(selector=None, body=None) -> ApiResponse

        Lists the sharing rules of the account. Read only.

        Kwargs:

        **selector**: *string* [optional] 'account_id'

        **body**: *dict or str* [optional] (data)
            | {
            |   "datasetIds": ["string"],
            |   "destinationAccountId": "string",
            |   "application": "AUDIENCE_HUB",
            |   "statuses": ["ACTIVE"],
            |   "activatedAfter": "string",
            |   "activatedBefore": "string",
            |   "nextToken": "string",
            |   "maxResults": 100
            | }
            | Status values: ACTIVE, PENDING, REVOKED_BY_DATASET,
            | REVOKED_BY_SHARING_GRANT, REVOKED_BY_USER, SHADOW

        Returns ApiResponse

            | **sharingRules**: *list*
            | **nextToken**: *string*
        """
        body = kwargs.pop('body', None)
        return self._request(kwargs.pop('path'), params=kwargs,
                             **({'data': Utils.convert_body(body, False)}
                                if body is not None else {}))

    @sp_endpoint('/adm/sharingRules/{}/revoke', method='PATCH',
                 headers=['Amazon-Ads-AccountId'])
    def revoke_sharing_rule(self, sharingRuleId, **kwargs) -> ApiResponse:
        r"""
        revoke_sharing_rule(sharingRuleId, selector=None) -> ApiResponse

        Revokes one sharing rule. The DataSet stops being visible to the
        destination; this is not reversible.

        path **sharingRuleId**: *string* | Required.

        Kwargs:

        **selector**: *string* [optional] 'account_id'

        Returns ApiResponse
            204 No Content on success.
        """
        return self._request(fill_query_params(kwargs.pop('path'), sharingRuleId),
                             params=kwargs)
