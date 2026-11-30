"""Ads Data Manager /adm.

Contract: Ads Data Manager 3.0, every route under ``/adm``. The family
identifies the caller with ``Amazon-Ads-AccountId``, so each route declares
that header.

Three routes carry a vendor media type: the two Datasets ones use
``admmetrics.v1`` and the audiences ingest route uses ``admAudiences.v1``.
Those build the schema in the body of the method, as Sponsored TV does with
``stCampaign.v<version>``, and send it as ``Accept`` and ``Content-Type``.

The routes that delete a DataSet or an identity, and the one that revokes a
sharing rule, are final. Nothing in the client calls them on its own.
"""

from ad_api.base import Client, sp_endpoint, ApiResponse, Utils, fill_query_params


class AdsDataManager(Client):
    r"""Ads Data Manager - /adm"""

    # ------------------------------------------------------------------
    # Audiences
    # ------------------------------------------------------------------

    @sp_endpoint('/adm/audiences', method='GET', headers=['Amazon-Ads-AccountId'])
    def list_audience_datasets(self, **kwargs) -> ApiResponse:
        r"""
        Lists all Audience DataSets. Read only.

        Keyword Args

        - ``selector`` (str): ``'account_id'``. [optional]
        - ``nextToken`` (str): pagination token. [optional]
        - ``limit`` (int): page size. [optional]

        Returns
            ApiResponse with ``dataSets`` and ``nextToken``.
        """
        return self._request(kwargs.pop('path'), params=kwargs)

    @sp_endpoint('/adm/audiences/{}', method='GET', headers=['Amazon-Ads-AccountId'])
    def get_audience_dataset(self, dataSetId, **kwargs) -> ApiResponse:
        r"""
        Gets one Audience DataSet. Read only.

        Path Parameters

        - ``dataSetId`` (str): the DataSet. [required]

        Keyword Args

        - ``selector`` (str): ``'account_id'``. [optional]

        Returns
            ApiResponse with ``dataSetId``, ``name``, ``clientName``,
            ``countryCode``, ``createdBy``, ``dateCreated``, ``dataSetType``,
            ``lastModified``, ``lastModifiedBy``, ``schema``, ``description``,
            ``idRetention``, ``metadata``, ``partitionedBy`` and ``teeEnabled``.
        """
        return self._request(fill_query_params(kwargs.pop('path'), dataSetId), params=kwargs)

    @sp_endpoint('/adm/audiences', method='POST', headers=['Amazon-Ads-AccountId'])
    def create_audience_dataset(self, **kwargs) -> ApiResponse:
        r"""
        Creates an Audience DataSet. It holds no members until they are ingested.

        Request Body [Required]
            | **name** (str): the DataSet name.
            | **countryCode** (str): ISO 3166-1 alpha-2.
            | **description** (str). [optional]
            | **idRetention** (bool). [optional]
            | **teeEnabled** (bool). [optional]

        Keyword Args

        - ``selector`` (str): ``'account_id'``. [optional]

        Returns
            ApiResponse with the new ``dataSetId`` and the DataSet as stored.
        """
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'), data=body, params=kwargs)

    @sp_endpoint('/adm/audiences/{}/members', method='POST', headers=['Amazon-Ads-AccountId'])
    def ingest_audiences(self, dataSetId, version: int = 1, **kwargs) -> ApiResponse:
        r"""
        Adds or removes members of one Audience DataSet.

        Path Parameters

        - ``dataSetId`` (str): the DataSet. [required]

        Request Body [Required]
            | **members** (list): each entry has **action** (``CREATE`` or
            |   ``DELETE``), **externalUserId**, **userIdentity** and an
            |   optional **userConsent**.

        Keyword Args

        - ``version`` (int): media type version. Defaults to 1.
        - ``selector`` (str): ``'account_id'``. [optional]

        Returns
            ApiResponse with ``ingressId`` and the rejected ``errors``.
        """
        schema = 'application/vnd.admAudiences.v' + str(version) + '+json'
        headers = {'Accept': schema, 'Content-Type': schema}
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path'), dataSetId), data=body, params=kwargs, headers=headers)

    # ------------------------------------------------------------------
    # Terms
    # ------------------------------------------------------------------

    @sp_endpoint('/adm/terms', method='GET', headers=['Amazon-Ads-AccountId'])
    def get_terms(self, **kwargs) -> ApiResponse:
        r"""
        Gets the Ads Data Manager Terms and Conditions. Read only.

        Keyword Args

        - ``selector`` (str): ``'account_id'``. [optional]

        Returns
            ApiResponse with ``hasAccepted``, the ``agreementToken`` that
            acceptance needs and the ``agreementContent`` as HTML.
        """
        return self._request(kwargs.pop('path'), params=kwargs)

    @sp_endpoint('/adm/terms', method='PATCH', headers=['Amazon-Ads-AccountId'])
    def set_terms_acceptance(self, **kwargs) -> ApiResponse:
        r"""
        Accepts the Ads Data Manager Terms. This is a legal acceptance on the
        account; nothing calls it for you.

        Request Body [Required]
            | **agreementToken** (str): from ``get_terms``.
            | **hasAccepted** (bool): true.

        Keyword Args

        - ``selector`` (str): ``'account_id'``. [optional]

        Returns
            ApiResponse, 204 No Content on success.
        """
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'), data=body, params=kwargs)

    # ------------------------------------------------------------------
    # Data rooms
    # ------------------------------------------------------------------

    @sp_endpoint('/adm/datarooms', method='GET', headers=['Amazon-Ads-AccountId'])
    def get_dataroom(self, **kwargs) -> ApiResponse:
        r"""
        Gets the Data room assigned to the account. Read only. Answers 404 while
        the room does not exist.

        Keyword Args

        - ``selector`` (str): ``'account_id'``. [optional]

        Returns
            ApiResponse with ``accountId``, ``assignedToAccountId``,
            ``creationDateTime`` and ``region``.
        """
        return self._request(kwargs.pop('path'), params=kwargs)

    @sp_endpoint('/adm/datarooms', method='POST', headers=['Amazon-Ads-AccountId'])
    def create_dataroom(self, **kwargs) -> ApiResponse:
        r"""
        Creates the Data room for the account. No body: the service assigns the
        region.

        Keyword Args

        - ``selector`` (str): ``'account_id'``. [optional]

        Returns
            ApiResponse with ``accountId``, ``assignedToAccountId``,
            ``creationDateTime`` and ``region``.
        """
        return self._request(kwargs.pop('path'), params=kwargs)

    @sp_endpoint('/adm/datarooms/metadata', method='GET', headers=['Amazon-Ads-AccountId'])
    def get_dataroom_metadata(self, **kwargs) -> ApiResponse:
        r"""
        Gets the Data room counters. Read only.

        Keyword Args

        - ``selector`` (str): ``'account_id'``. [optional]

        Returns
            ApiResponse with ``totalDataSets``, ``dataSetsInUse``,
            ``activeDestinations`` and ``linkedAccounts``.
        """
        return self._request(kwargs.pop('path'), params=kwargs)

    # ------------------------------------------------------------------
    # Datasets
    # ------------------------------------------------------------------

    @sp_endpoint('/adm/datasets/list', method='POST', headers=['Amazon-Ads-AccountId'])
    def list_dataset_details(self, version: int = 1, **kwargs) -> ApiResponse:
        r"""
        Lists the DataSets registered in the account. Read only.

        Request Body [Optional]
            | **datasetIds** (list): narrow to these ids.

        Keyword Args

        - ``version`` (int): media type version. Defaults to 1.
        - ``search`` (str): free text over the names. [optional]
        - ``order`` (str): sort order. [optional]
        - ``nextToken`` (str): pagination token. [optional]
        - ``maxResults`` (int): page size. [optional]
        - ``selector`` (str): ``'account_id'``. [optional]

        Returns
            ApiResponse with ``datasets`` and ``nextToken``.
        """
        schema = 'application/vnd.admmetrics.v' + str(version) + '+json'
        headers = {'Accept': schema, 'Content-Type': schema}
        body = Utils.convert_body(kwargs.pop('body', {}), False)
        return self._request(kwargs.pop('path'), data=body, params=kwargs, headers=headers)

    @sp_endpoint('/adm/datasets/{}', method='DELETE', headers=['Amazon-Ads-AccountId'])
    def delete_dataset(self, dataSetId, **kwargs) -> ApiResponse:
        r"""
        Deletes a DataSet and the data in it. Final; nothing calls it.

        Path Parameters

        - ``dataSetId`` (str): the DataSet. [required]

        Keyword Args

        - ``selector`` (str): ``'account_id'``. [optional]

        Returns
            ApiResponse, 204 No Content on success.
        """
        return self._request(fill_query_params(kwargs.pop('path'), dataSetId), params=kwargs)

    @sp_endpoint('/adm/datasets/{}/metrics', method='GET', headers=['Amazon-Ads-AccountId'])
    def get_dataset_metrics(self, dataSetId, **kwargs) -> ApiResponse:
        r"""
        Gets the counters and the match rate of one DataSet. Read only.

        Path Parameters

        - ``dataSetId`` (str): the DataSet. [required]

        Keyword Args

        - ``selector`` (str): ``'account_id'``. [optional]

        Returns
            ApiResponse with ``dataSetId``, ``dataSetType``, ``dataSetSource``,
            ``acceptedCount``, ``invalidRecordCount``, ``matchRecordPercentage``,
            ``dateCreated``, ``lastModified``, ``description``, ``countryCode``
            and ``metadata``.
        """
        return self._request(fill_query_params(kwargs.pop('path'), dataSetId), params=kwargs)

    @sp_endpoint('/adm/datasets/{}/metrics/aggregates', method='POST', headers=['Amazon-Ads-AccountId'])
    def get_dataset_aggregates(self, dataSetId, version: int = 1, **kwargs) -> ApiResponse:
        r"""
        Gets the time series of one DataSet between two dates. Read only.

        Path Parameters

        - ``dataSetId`` (str): the DataSet. [required]

        Request Body [Required]
            | **startDate** (str): first day, ISO date.
            | **endDate** (str): last day, ISO date.
            | **metrics** (list): ``CONSENTED``, ``RECEIVED``, ``RESOLVED``
            |   or ``VALID``. [optional]

        Keyword Args

        - ``version`` (int): media type version. Defaults to 1.
        - ``selector`` (str): ``'account_id'``. [optional]

        Returns
            ApiResponse with ``metrics``, the DatasetTimeSeries.
        """
        schema = 'application/vnd.admmetrics.v' + str(version) + '+json'
        headers = {'Accept': schema, 'Content-Type': schema}
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path'), dataSetId), data=body, params=kwargs, headers=headers)

    # ------------------------------------------------------------------
    # Identity Deletion
    # ------------------------------------------------------------------

    @sp_endpoint('/adm/identities/delete', method='POST', headers=['Amazon-Ads-AccountId'])
    def delete_identities(self, **kwargs) -> ApiResponse:
        r"""
        Deletes end-user identities from the DataSets. Final; nothing calls it.

        Request Body [Required]
            | **targetIdentities** (list): each entry is ``{"externalUserId": ...}``
            |   or ``{"identity": {...}}`` with hashed PII.

        Keyword Args

        - ``selector`` (str): ``'account_id'``. [optional]

        Returns
            ApiResponse with the result of the deletion.
        """
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'), data=body, params=kwargs)

    # ------------------------------------------------------------------
    # Sharing Rules
    # ------------------------------------------------------------------

    @sp_endpoint('/adm/sharingRules', method='POST', headers=['Amazon-Ads-AccountId'])
    def create_sharing_rule(self, **kwargs) -> ApiResponse:
        r"""
        Shares one DataSet with another account or application.

        Request Body [Required]
            | **application** (str): ``AMAZON_MARKETING_CLOUD``, ``AUDIENCE_HUB``,
            |   ``DSP_AUDIENCES``, ``EVENTS_MANAGER``, ``GEO_LOCATIONS`` or
            |   ``PG_DEALS``.
            | **dataSetId** (str).
            | **destinationAccountId** (str).
            | **marketplaceId** (str).
            | **metadata** (object): application metadata.
            | **accountEntityId** (str). [optional]

        Keyword Args

        - ``selector`` (str): ``'account_id'``. [optional]

        Returns
            ApiResponse with the ``sharingRuleId``, its ``status`` and the rule.
        """
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'), data=body, params=kwargs)

    @sp_endpoint('/adm/sharingRules/list', method='POST', headers=['Amazon-Ads-AccountId'])
    def list_sharing_rules(self, **kwargs) -> ApiResponse:
        r"""
        Lists the sharing rules of the account. Read only.

        Request Body [Optional]
            | **datasetIds**, **statuses** (lists), **destinationAccountId**,
            |   **application**, **activatedAfter**, **activatedBefore**,
            |   **nextToken**, **maxResults**.
            | Status values: ``ACTIVE``, ``PENDING``, ``SHADOW``,
            |   ``REVOKED_BY_DATASET``, ``REVOKED_BY_SHARING_GRANT``,
            |   ``REVOKED_BY_USER``.

        Keyword Args

        - ``selector`` (str): ``'account_id'``. [optional]

        Returns
            ApiResponse with ``sharingRules`` and ``nextToken``.
        """
        body = Utils.convert_body(kwargs.pop('body', {}), False)
        return self._request(kwargs.pop('path'), data=body, params=kwargs)

    @sp_endpoint('/adm/sharingRules/{}/revoke', method='PATCH', headers=['Amazon-Ads-AccountId'])
    def revoke_sharing_rule(self, sharingRuleId, **kwargs) -> ApiResponse:
        r"""
        Revokes one sharing rule. Final; the DataSet stops being visible to the
        destination.

        Path Parameters

        - ``sharingRuleId`` (str): the rule. [required]

        Keyword Args

        - ``selector`` (str): ``'account_id'``. [optional]

        Returns
            ApiResponse, 204 No Content on success.
        """
        return self._request(fill_query_params(kwargs.pop('path'), sharingRuleId), params=kwargs)
