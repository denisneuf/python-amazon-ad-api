"""DSP ad creative association /dsp/v1/adCreatives/associations/adGroups.

Contract: DSP Ad Creative Association API V1 3.0, the second child of
*Creative management*. Six operations over five paths: the PATCH and the POST
share one, which is why the vendor tree counts five.

**The media types have no version at all.** They are fixed names, and one of them
carries a typo from the contract itself: ``dspadcreativeassocation...``, with a
single ``c`` in *association*. It is spelled that way in every route, so it is
copied verbatim. Do not correct it: the service answers what it answers.

The two ``list`` routes use a ``...listeligiblecreatives`` type and a
``dspcreativeAssociationModeration.v1`` type, the only one here with a version.

``Amazon-Advertising-API-ClientId`` and ``Amazon-Ads-AccountId`` are required,
``Scope`` is optional.

207 on the create, the update and the delete; 200 on the three reads.
"""

from ad_api.base import Client, sp_endpoint, fill_query_params, ApiResponse, Utils


class DspAdCreativeAssociation(Client):
    r"""DSP ad creative association - /dsp/v1/adCreatives/associations/adGroups

    Documentation: https://advertising.amazon.com/API/docs/en-us/dsp-ad-creative-association

    Manages ad creative to ad group associations. Media types have **no version**
    (fixed names). Note: contract typo ``dspadcreativeassocation`` (single 'c')
    preserved verbatim. Uses ``application/vnd.dspadcreativeassocationadgroupresource+json``
    for CRUD, ``...listeligiblecreativesresource+json`` for eligible creatives,
    ``vnd.dspcreativeAssociationModeration.v1+json`` for moderations.
    Requires ``Amazon-Advertising-API-ClientId`` and ``Amazon-Ads-AccountId``;
    ``Amazon-Advertising-API-Scope`` optional. ``selector`` chooses ``profile_id`` | ``account_id``.
    Writes: **207** multi-status; Reads: **200**.
    """

    @sp_endpoint('/dsp/v1/adCreatives/associations/adGroups', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def create_associations(self, **kwargs) -> ApiResponse:
        r"""
        Associates creatives with an ad group.

        **selector** (str): ``profile_id`` or ``account_id`` [optional]

        Request Body [Required]
            Media type: ``application/vnd.dspadcreativeassocationadgroupresource+json``

            .. list-table::
               :header-rows: 1
               :widths: 20 20 10 50

               * - Field
                 - Type
                 - Required
                 - Description
               * - **adGroupId**
                 - str
                 - **Yes**
                 - Ad group identifier.
               * - **creativeIds**
                 - list[str]
                 - **Yes**
                 - Array of creative IDs to associate.

        Returns
            ApiResponse: **207** multi-status, one per association.

            .. list-table::
               :header-rows: 1
               :widths: 20 20 60

               * - Field
                 - Type
                 - Description
               * - **associations**
                 - list
                 - Array of association results.
               * - **associations[].creativeId**
                 - str
                 - Creative identifier.
               * - **associations[].adGroupId**
                 - str
                 - Ad group identifier.
               * - **associations[].status**
                 - str
                 - Association status.
               * - **associations[].errors**
                 - list
                 - Error details if any.
               * - **requestId**
                 - str
                 - Request identifier.

        Error responses: ``400``, ``401``, ``403``, ``429``, ``500`` as application/json Error object.
        """
        media_type = 'application/vnd.dspadcreativeassocationadgroupresource+json'
        headers = {"Accept": media_type, "Content-Type": media_type}
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/v1/adCreatives/associations/adGroups', method='PATCH',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def update_associations(self, **kwargs) -> ApiResponse:
        r"""
        Updates the associations of an ad group. Same path as the create.

        **selector** (str): ``profile_id`` or ``account_id`` [optional]

        Request Body [Required]
            Media type: ``application/vnd.dspadcreativeassocationadgroupresource+json``

            .. list-table::
               :header-rows: 1
               :widths: 20 20 10 50

               * - Field
                 - Type
                 - Required
                 - Description
               * - **adGroupId**
                 - str
                 - **Yes**
                 - Ad group identifier.
               * - **creativeIds**
                 - list[str]
                 - **Yes**
                 - Array of creative IDs to set as associated.

        Returns
            ApiResponse: **207** multi-status.

            .. list-table::
               :header-rows: 1
               :widths: 20 20 60

               * - Field
                 - Type
                 - Description
               * - **associations**
                 - list
                 - Array of association results.
               * - **associations[].creativeId**
                 - str
                 - Creative identifier.
               * - **associations[].adGroupId**
                 - str
                 - Ad group identifier.
               * - **associations[].status**
                 - str
                 - Association status.
               * - **associations[].errors**
                 - list
                 - Error details if any.
               * - **requestId**
                 - str
                 - Request identifier.

        Error responses: ``400``, ``401``, ``403``, ``429``, ``500`` as application/json Error object.
        """
        media_type = 'application/vnd.dspadcreativeassocationadgroupresource+json'
        headers = {"Accept": media_type, "Content-Type": media_type}
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/v1/adCreatives/associations/adGroups/delete', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def delete_associations(self, **kwargs) -> ApiResponse:
        r"""
        Removes associations. A POST with ``/delete``: the list goes in the body.

        **selector** (str): ``profile_id`` or ``account_id`` [optional]

        Request Body [Required]
            Media type: ``application/vnd.dspadcreativeassocationadgroupresource+json``

            .. list-table::
               :header-rows: 1
               :widths: 20 20 10 50

               * - Field
                 - Type
                 - Required
                 - Description
               * - **adGroupId**
                 - str
                 - **Yes**
                 - Ad group identifier.
               * - **creativeIds**
                 - list[str]
                 - **Yes**
                 - Array of creative IDs to disassociate.

        Returns
            ApiResponse: **207** multi-status.

            .. list-table::
               :header-rows: 1
               :widths: 20 20 60

               * - Field
                 - Type
                 - Description
               * - **associations**
                 - list
                 - Array of deletion results.
               * - **associations[].creativeId**
                 - str
                 - Creative identifier.
               * - **associations[].adGroupId**
                 - str
                 - Ad group identifier.
               * - **associations[].status**
                 - str
                 - Deletion status.
               * - **associations[].errors**
                 - list
                 - Error details if any.
               * - **requestId**
                 - str
                 - Request identifier.

        Error responses: ``400``, ``401``, ``403``, ``429``, ``500`` as application/json Error object.
        """
        media_type = 'application/vnd.dspadcreativeassocationadgroupresource+json'
        headers = {"Accept": media_type, "Content-Type": media_type}
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/v1/adCreatives/associations/adGroups/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def list_associations(self, **kwargs) -> ApiResponse:
        r"""
        Lists the creatives associated with an ad group. Read only.

        **selector** (str): ``profile_id`` or ``account_id`` [optional]

        Request Body [Optional]
            Media type: ``application/vnd.dspadcreativeassocationadgroupresource+json``

            .. list-table::
               :header-rows: 1
               :widths: 20 20 10 50

               * - Field
                 - Type
                 - Required
                 - Description
               * - **filters**
                 - object
                 - No
                 - Filter criteria.
               * - **filters.adGroupIdFilter**
                 - object
                 - No
                 - Filter by ad group ID.
               * - **filters.adGroupIdFilter.adGroupIds**
                 - list[str]
                 - No
                 - Array of ad group IDs.
               * - **filters.creativeIdFilter**
                 - object
                 - No
                 - Filter by creative IDs.
               * - **filters.creativeIdFilter.creativeIds**
                 - list[str]
                 - No
                 - Array of creative IDs.
               * - **pagination**
                 - object
                 - No
                 - Pagination settings.
               * - **pagination.pageSize**
                 - int
                 - No
                 - Page size [1,1000], default 100.
               * - **pagination.nextToken**
                 - str
                 - No
                 - Pagination token from previous response.

        Returns
            ApiResponse: ``200``.

            .. list-table::
               :header-rows: 1
               :widths: 20 20 60

               * - Field
                 - Type
                 - Description
               * - **associations**
                 - list
                 - Array of association objects.
               * - **associations[].creativeId**
                 - str
                 - Creative identifier.
               * - **associations[].adGroupId**
                 - str
                 - Ad group identifier.
               * - **associations[].creativeName**
                 - str
                 - Creative name.
               * - **associations[].creativeType**
                 - str
                 - Creative type.
               * - **associations[].status**
                 - str
                 - Association status.
               * - **associations[].associatedAt**
                 - str
                 - ISO 8601 association timestamp.
               * - **nextToken**
                 - str
                 - Pagination token for next page.
               * - **totalResults**
                 - int
                 - Total matching results.

        Error responses: ``400``, ``401``, ``403``, ``429``, ``500`` as application/json Error object.
        """
        media_type = 'application/vnd.dspadcreativeassocationadgroupresource+json'
        headers = {"Accept": media_type, "Content-Type": media_type}
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/v1/adCreatives/associations/adGroups/eligibleCreatives/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def list_eligible_creatives(self, **kwargs) -> ApiResponse:
        r"""
        Lists the creatives that can still be associated with an ad group. Read
        only. Its media type is the only one of the family with a different name.

        **selector** (str): ``profile_id`` or ``account_id`` [optional]

        Request Body [Optional]
            Media type: ``application/vnd.dspadcreativeassocationadgrouplisteligiblecreativesresource+json``

            .. list-table::
               :header-rows: 1
               :widths: 20 20 10 50

               * - Field
                 - Type
                 - Required
                 - Description
               * - **filters**
                 - object
                 - No
                 - Filter criteria.
               * - **filters.adGroupIdFilter**
                 - object
                 - **Yes**
                 - Filter by ad group ID (required).
               * - **filters.adGroupIdFilter.adGroupIds**
                 - list[str]
                 - **Yes**
                 - Array of ad group IDs (typically one).
               * - **filters.creativeTypeFilter**
                 - object
                 - No
                 - Filter by creative type.
               * - **filters.creativeTypeFilter.types**
                 - list[str]
                 - No
                 - Array of creative types.
               * - **pagination**
                 - object
                 - No
                 - Pagination settings.
               * - **pagination.pageSize**
                 - int
                 - No
                 - Page size [1,1000], default 100.
               * - **pagination.nextToken**
                 - str
                 - No
                 - Pagination token from previous response.

        Returns
            ApiResponse: ``200``.

            .. list-table::
               :header-rows: 1
               :widths: 20 20 60

               * - Field
                 - Type
                 - Description
               * - **creatives**
                 - list
                 - Array of eligible creative objects.
               * - **creatives[].creativeId**
                 - str
                 - Creative identifier.
               * - **creatives[].name**
                 - str
                 - Creative name.
               * - **creatives[].creativeType**
                 - str
                 - Creative type.
               * - **creatives[].format**
                 - str
                 - Creative format.
               * - **creatives[].status**
                 - str
                 - Creative status.
               * - **creatives[].createdAt**
                 - str
                 - ISO 8601 creation timestamp.
               * - **nextToken**
                 - str
                 - Pagination token for next page.
               * - **totalResults**
                 - int
                 - Total matching results.

        Error responses: ``400``, ``401``, ``403``, ``429``, ``500`` as application/json Error object.
        """
        media_type = 'application/vnd.dspadcreativeassocationadgrouplisteligiblecreativesresource+json'
        headers = {"Accept": media_type, "Content-Type": media_type}
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/v1/adCreatives/associations/adGroups/moderations/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def list_moderations(self, **kwargs) -> ApiResponse:
        r"""
        Lists the moderation status of the creatives on an ad group. Read only.

        **selector** (str): ``profile_id`` or ``account_id`` [optional]

        Request Body [Optional]
            Media type: ``application/vnd.dspcreativeAssociationModeration.v1+json``

            .. list-table::
               :header-rows: 1
               :widths: 20 20 10 50

               * - Field
                 - Type
                 - Required
                 - Description
               * - **filters**
                 - object
                 - No
                 - Filter criteria.
               * - **filters.adGroupIdFilter**
                 - object
                 - No
                 - Filter by ad group ID.
               * - **filters.adGroupIdFilter.adGroupIds**
                 - list[str]
                 - No
                 - Array of ad group IDs.
               * - **filters.creativeIdFilter**
                 - object
                 - No
                 - Filter by creative IDs.
               * - **filters.creativeIdFilter.creativeIds**
                 - list[str]
                 - No
                 - Array of creative IDs.
               * - **filters.moderationStatusFilter**
                 - object
                 - No
                 - Filter by moderation status.
               * - **filters.moderationStatusFilter.statuses**
                 - list[str]
                 - No
                 - Array of statuses (``APPROVED``, ``REJECTED``, ``PENDING``).
               * - **pagination**
                 - object
                 - No
                 - Pagination settings.
               * - **pagination.pageSize**
                 - int
                 - No
                 - Page size [1,1000], default 100.
               * - **pagination.nextToken**
                 - str
                 - No
                 - Pagination token from previous response.

        Returns
            ApiResponse: ``200``.

            .. list-table::
               :header-rows: 1
               :widths: 20 20 60

               * - Field
                 - Type
                 - Description
               * - **moderations**
                 - list
                 - Array of moderation objects.
               * - **moderations[].creativeId**
                 - str
                 - Creative identifier.
               * - **moderations[].adGroupId**
                 - str
                 - Ad group identifier.
               * - **moderations[].moderationStatus**
                 - str
                 - Moderation status (``APPROVED``, ``REJECTED``, ``PENDING``).
               * - **moderations[].rejectionReasons**
                 - list[str]
                 - Rejection reasons if any.
               * - **moderations[].submittedAt**
                 - str
                 - ISO 8601 submission timestamp.
               * - **moderations[].reviewedAt**
                 - str
                 - ISO 8601 review timestamp.
               * - **nextToken**
                 - str
                 - Pagination token for next page.
               * - **totalResults**
                 - int
                 - Total matching results.

        Note
            This is the only route of the family whose media type carries a
            version: ``vnd.dspcreativeAssociationModeration.v1``.

        Error responses: ``400``, ``401``, ``403``, ``429``, ``500`` as application/json Error object.
        """
        media_type = 'application/vnd.dspcreativeAssociationModeration.v1+json'
        headers = {"Accept": media_type, "Content-Type": media_type}
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)