"""Inherited settings /dsp/v1/inheritedSettings.

Contract: Inherited Settings API - V1 3.0. Six operations over six paths: the
settings themselves, their general variant, and the matching deletes and lists.

Plain ``application/json``, no version. All three headers are required,
``Scope`` included.

The four writes answer 207; the two lists answer 200.
"""

from ad_api.base import Client, sp_endpoint, fill_query_params, ApiResponse, Utils


class DspInheritedSettings(Client):
    r"""Inherited settings - /dsp/v1/inheritedSettings

    Documentation: https://advertising.amazon.com/API/docs/en-us/dsp-inherited-settings

    Manages inherited settings for DSP campaigns (ad-level settings inherited from
    parent entities). Plain ``application/json``. Requires ``Scope`` and
    ``AccountId``. ``selector`` chooses ``profile_id`` | ``account_id``.
    Writes (create/delete): **207** multi-status. Reads (list): **200**.
    """

    @sp_endpoint('/dsp/v1/inheritedSettings', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def create_inherited_settings(self, **kwargs) -> ApiResponse:
        r"""
        Creates inherited settings for ad groups/campaigns.

        **selector** (str): ``profile_id`` or ``account_id`` [optional]

        Request Body [Required]
            Media type: ``application/json``

            .. list-table::
               :header-rows: 1
               :widths: 30 20 10 40

               * - Field
                 - Type
                 - Required
                 - Description
               * - **adGroupId**
                 - str
                 - **Yes**
                 - Ad group identifier.
               * - **settings**
                 - object
                 - **Yes**
                 - Settings to inherit.
               * - **settings.budgetOptimization**
                 - bool
                 - No
                 - Enable budget optimization.
               * - **settings.pacing**
                 - bool
                 - No
                 - Enable pacing.
               * - **settings.targetingInheritance**
                 - bool
                 - No
                 - Enable targeting inheritance.

        Headers

        - **Amazon-Advertising-API-ClientId** (str, required): Client identifier.
        - **Amazon-Advertising-API-Scope** (str, required): Profile identifier.
        - **Amazon-Ads-AccountId** (str, required): Account identifier.
        - **Content-Type**: application/json (set automatically)
        - **Accept**: application/json (set automatically)

        Returns

        ApiResponse: **207** multi-status.

        .. list-table::
           :header-rows: 1
           :widths: 30 20 50

           * - Field
             - Type
             - Description
           * - **settings**
             - list
             - Array of setting results.
           * - **settings[].adGroupId**
             - str
             - Ad group identifier.
           * - **settings[].status**
             - str
             - Operation status.
           * - **settings[].errors**
             - list
             - Error objects if any.
           * - **requestId**
             - str
             - Request identifier.

        Error responses: ``400``, ``401``, ``403``, ``429``, ``500`` as application/json Error object.
        """
        headers = {'Accept': 'application/json',
                   'Content-Type': 'application/json'}
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path')),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/v1/inheritedSettings/delete', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def delete_inherited_settings(self, **kwargs) -> ApiResponse:
        r"""
        Deletes inherited settings for ad groups/campaigns.

        **selector** (str): ``profile_id`` or ``account_id`` [optional]

        Request Body [Required]
            Media type: ``application/json``

            .. list-table::
               :header-rows: 1
               :widths: 25 20 10 45

               * - Field
                 - Type
                 - Required
                 - Description
               * - **adGroupIds**
                 - list[str]
                 - **Yes**
                 - Array of ad group identifiers.

        Headers

        - **Amazon-Advertising-API-ClientId** (str, required): Client identifier.
        - **Amazon-Advertising-API-Scope** (str, required): Profile identifier.
        - **Amazon-Ads-AccountId** (str, required): Account identifier.
        - **Content-Type**: application/json (set automatically)
        - **Accept**: application/json (set automatically)

        Returns

        ApiResponse: **207** multi-status.

        .. list-table::
           :header-rows: 1
           :widths: 30 20 50

           * - Field
             - Type
             - Description
           * - **settings**
             - list
             - Array of deletion results.
           * - **settings[].adGroupId**
             - str
             - Ad group identifier.
           * - **settings[].status**
             - str
             - Operation status.
           * - **settings[].errors**
             - list
             - Error objects if any.
           * - **requestId**
             - str
             - Request identifier.

        Error responses: ``400``, ``401``, ``403``, ``429``, ``500`` as application/json Error object.
        """
        headers = {'Accept': 'application/json',
                   'Content-Type': 'application/json'}
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path')),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/v1/inheritedSettings/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def list_inherited_settings(self, **kwargs) -> ApiResponse:
        r"""
        Lists inherited settings for ad groups/campaigns. Read only.

        **selector** (str): ``profile_id`` or ``account_id`` [optional]

        Request Body [Optional]
            Media type: ``application/json``

            .. list-table::
               :header-rows: 1
               :widths: 30 20 10 40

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
                 - Filter by ad group IDs.
               * - **filters.adGroupIdFilter.adGroupIds**
                 - list[str]
                 - No
                 - Array of ad group IDs.
               * - **filters.campaignIdFilter**
                 - object
                 - No
                 - Filter by campaign IDs.
               * - **filters.campaignIdFilter.campaignIds**
                 - list[str]
                 - No
                 - Array of campaign IDs.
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

        Headers

        - **Amazon-Advertising-API-ClientId** (str, required): Client identifier.
        - **Amazon-Advertising-API-Scope** (str, required): Profile identifier.
        - **Amazon-Ads-AccountId** (str, required): Account identifier.
        - **Content-Type**: application/json (set automatically)
        - **Accept**: application/json (set automatically)

        Returns

        ApiResponse: ``200``, with the settings.

        .. list-table::
           :header-rows: 1
           :widths: 30 20 50

           * - Field
             - Type
             - Description
           * - **settings**
             - list
             - Array of inherited settings objects.
           * - **settings[].adGroupId**
             - str
             - Ad group identifier.
           * - **settings[].campaignId**
             - str
             - Campaign identifier.
           * - **settings[].budgetOptimization**
             - bool
             - Budget optimization enabled.
           * - **settings[].pacing**
             - bool
             - Pacing enabled.
           * - **settings[].targetingInheritance**
             - bool
             - Targeting inheritance enabled.
           * - **settings[].updatedAt**
             - str
             - Last update timestamp.
           * - **nextToken**
             - str
             - Pagination token for next page.
           * - **totalResults**
             - int
             - Total matching results.

        Error responses: ``400``, ``401``, ``403``, ``429``, ``500`` as application/json Error object.
        """
        headers = {'Accept': 'application/json',
                   'Content-Type': 'application/json'}
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path')),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/v1/inheritedSettings/general', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def create_general_settings(self, **kwargs) -> ApiResponse:
        r"""
        Creates the general inherited settings (account-level defaults).

        **selector** (str): ``profile_id`` or ``account_id`` [optional]

        Request Body [Required]
            Media type: ``application/json``

            .. list-table::
               :header-rows: 1
               :widths: 30 20 10 40

               * - Field
                 - Type
                 - Required
                 - Description
               * - **settings**
                 - object
                 - **Yes**
                 - General settings to apply as defaults.
               * - **settings.budgetOptimization**
                 - bool
                 - No
                 - Enable budget optimization by default.
               * - **settings.pacing**
                 - bool
                 - No
                 - Enable pacing by default.
               * - **settings.targetingInheritance**
                 - bool
                 - No
                 - Enable targeting inheritance by default.

        Headers

        - **Amazon-Advertising-API-ClientId** (str, required): Client identifier.
        - **Amazon-Advertising-API-Scope** (str, required): Profile identifier.
        - **Amazon-Ads-AccountId** (str, required): Account identifier.
        - **Content-Type**: application/json (set automatically)
        - **Accept**: application/json (set automatically)

        Returns

        ApiResponse: **207** multi-status.

        .. list-table::
           :header-rows: 1
           :widths: 30 20 50

           * - Field
             - Type
             - Description
           * - **settings**
             - object
             - Created general settings.
           * - **settings.budgetOptimization**
             - bool
             - Budget optimization enabled by default.
           * - **settings.pacing**
             - bool
             - Pacing enabled by default.
           * - **settings.targetingInheritance**
             - bool
             - Targeting inheritance enabled by default.
           * - **settings.updatedAt**
             - str
             - Last update timestamp.
           * - **requestId**
             - str
             - Request identifier.

        Error responses: ``400``, ``401``, ``403``, ``429``, ``500`` as application/json Error object.
        """
        headers = {'Accept': 'application/json',
                   'Content-Type': 'application/json'}
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path')),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/v1/inheritedSettings/general/delete', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def delete_general_settings(self, **kwargs) -> ApiResponse:
        r"""
        Deletes the general inherited settings (account-level defaults).

        **selector** (str): ``profile_id`` or ``account_id`` [optional]

        Request Body [Required]
            Media type: ``application/json``

            .. list-table::
               :header-rows: 1
               :widths: 30 20 10 40

               * - Field
                 - Type
                 - Required
                 - Description
               * - **settings**
                 - object
                 - **Yes**
                 - Settings to delete (keys to remove).
               * - **settings.budgetOptimization**
                 - bool
                 - No
                 - Remove budget optimization default.
               * - **settings.pacing**
                 - bool
                 - No
                 - Remove pacing default.
               * - **settings.targetingInheritance**
                 - bool
                 - No
                 - Remove targeting inheritance default.

        Headers

        - **Amazon-Advertising-API-ClientId** (str, required): Client identifier.
        - **Amazon-Advertising-API-Scope** (str, required): Profile identifier.
        - **Amazon-Ads-AccountId** (str, required): Account identifier.
        - **Content-Type**: application/json (set automatically)
        - **Accept**: application/json (set automatically)

        Returns

        ApiResponse: **207** multi-status.

        .. list-table::
           :header-rows: 1
           :widths: 30 20 50

           * - Field
             - Type
             - Description
           * - **settings**
             - object
             - Deleted settings confirmation.
           * - **requestId**
             - str
             - Request identifier.

        Error responses: ``400``, ``401``, ``403``, ``429``, ``500`` as application/json Error object.
        """
        headers = {'Accept': 'application/json',
                   'Content-Type': 'application/json'}
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path')),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/v1/inheritedSettings/general/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def list_general_settings(self, **kwargs) -> ApiResponse:
        r"""
        Lists the general inherited settings (account-level defaults). Read only.

        **selector** (str): ``profile_id`` or ``account_id`` [optional]

        Request Body [Optional]
            Media type: ``application/json``

            .. list-table::
               :header-rows: 1
               :widths: 30 20 10 40

               * - Field
                 - Type
                 - Required
                 - Description
               * - **filters**
                 - object
                 - No
                 - Filter criteria.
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

        Headers

        - **Amazon-Advertising-API-ClientId** (str, required): Client identifier.
        - **Amazon-Advertising-API-Scope** (str, required): Profile identifier.
        - **Amazon-Ads-AccountId** (str, required): Account identifier.
        - **Content-Type**: application/json (set automatically)
        - **Accept**: application/json (set automatically)

        Returns

        ApiResponse: ``200``, with the settings.

        .. list-table::
           :header-rows: 1
           :widths: 30 20 50

           * - Field
             - Type
             - Description
           * - **settings**
             - object
             - General inherited settings.
           * - **settings.budgetOptimization**
             - bool
             - Budget optimization enabled by default.
           * - **settings.pacing**
             - bool
             - Pacing enabled by default.
           * - **settings.targetingInheritance**
             - bool
             - Targeting inheritance enabled by default.
           * - **settings.updatedAt**
             - str
             - Last update timestamp.
           * - **nextToken**
             - str
             - Pagination token for next page.
           * - **totalResults**
             - int
             - Total matching results.

        Error responses: ``400``, ``401``, ``403``, ``429``, ``500`` as application/json Error object.
        """
        headers = {'Accept': 'application/json',
                   'Content-Type': 'application/json'}
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path')),
                             data=body, params=kwargs, headers=headers)