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

        Request Body [Required]
            Media type: ``application/json``
            | **adGroupId** (str): Ad group identifier. [required]
            | **settings** (object): Settings to inherit. [required]
            |   **budgetOptimization** (bool): Enable budget optimization. [optional]
            |   **pacing** (bool): Enable pacing. [optional]
            |   **targetingInheritance** (bool): Enable targeting inheritance. [optional]

        Keyword Args

        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, **207** multi-status.
            Response schema: ``InheritedSettingsCreateResponse``.
            | **settings** (list): Array of setting results.
            |   Each: **adGroupId** (str), **status** (str), **errors** (list).
            | **requestId** (str): Request identifier.
        """
        headers = {'Accept': 'application/json'}
        headers['Content-Type'] = 'application/json'
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/v1/inheritedSettings/delete', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def delete_inherited_settings(self, **kwargs) -> ApiResponse:
        r"""
        Deletes inherited settings for ad groups/campaigns.

        Request Body [Required]
            Media type: ``application/json``
            | **adGroupIds** (list[str]): Array of ad group identifiers. [required]

        Keyword Args

        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, **207** multi-status.
            Response schema: ``InheritedSettingsDeleteResponse``.
            | **settings** (list): Array of deletion results.
            |   Each: **adGroupId** (str), **status** (str), **errors** (list).
            | **requestId** (str): Request identifier.
        """
        headers = {'Accept': 'application/json'}
        headers['Content-Type'] = 'application/json'
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/v1/inheritedSettings/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def list_inherited_settings(self, **kwargs) -> ApiResponse:
        r"""
        Lists inherited settings for ad groups/campaigns. Read only.

        Request Body [Optional]
            Media type: ``application/json``
            | **filters** (object): Filter criteria. [optional]
            |   **adGroupIdFilter** (object): Filter by ad group IDs.
            |     **adGroupIds** (list[str]): Array of ad group IDs.
            |   **campaignIdFilter** (object): Filter by campaign IDs.
            |     **campaignIds** (list[str]): Array of campaign IDs.
            | **pagination** (object): Pagination settings.
            |   **pageSize** (int): Page size [1,1000], default 100.
            |   **nextToken** (str): Pagination token from previous response.

        Keyword Args

        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, ``200``, with the settings.
            Response schema: ``InheritedSettingsListResponse``.
            | **settings** (list): Array of inherited settings objects.
            |   Each: **adGroupId** (str), **campaignId** (str),
            |     **budgetOptimization** (bool), **pacing** (bool),
            |     **targetingInheritance** (bool), **updatedAt** (str).
            | **nextToken** (str): Pagination token for next page.
            | **totalResults** (int): Total matching results.
        """
        headers = {'Accept': 'application/json'}
        headers['Content-Type'] = 'application/json'
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/v1/inheritedSettings/general', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def create_general_settings(self, **kwargs) -> ApiResponse:
        r"""
        Creates the general inherited settings (account-level defaults).

        Request Body [Required]
            Media type: ``application/json``
            | **settings** (object): General settings to apply as defaults. [required]
            |   **budgetOptimization** (bool): Enable budget optimization by default. [optional]
            |   **pacing** (bool): Enable pacing by default. [optional]
            |   **targetingInheritance** (bool): Enable targeting inheritance by default. [optional]

        Keyword Args

        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, **207** multi-status.
            Response schema: ``GeneralInheritedSettingsCreateResponse``.
            | **settings** (object): Created general settings.
            |   **budgetOptimization** (bool), **pacing** (bool),
            |     **targetingInheritance** (bool), **updatedAt** (str).
            | **requestId** (str): Request identifier.
        """
        headers = {'Accept': 'application/json'}
        headers['Content-Type'] = 'application/json'
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/v1/inheritedSettings/general/delete', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def delete_general_settings(self, **kwargs) -> ApiResponse:
        r"""
        Deletes the general inherited settings (account-level defaults).

        Request Body [Required]
            Media type: ``application/json``
            | **settings** (object): Settings to delete (keys to remove). [required]
            |   **budgetOptimization** (bool): Remove budget optimization default. [optional]
            |   **pacing** (bool): Remove pacing default. [optional]
            |   **targetingInheritance** (bool): Remove targeting inheritance default. [optional]

        Keyword Args

        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, **207** multi-status.
            Response schema: ``GeneralInheritedSettingsDeleteResponse``.
            | **settings** (object): Deleted settings confirmation.
            | **requestId** (str): Request identifier.
        """
        headers = {'Accept': 'application/json'}
        headers['Content-Type'] = 'application/json'
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/v1/inheritedSettings/general/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def list_general_settings(self, **kwargs) -> ApiResponse:
        r"""
        Lists the general inherited settings (account-level defaults). Read only.

        Request Body [Optional]
            Media type: ``application/json``
            | **filters** (object): Filter criteria. [optional]
            | **pagination** (object): Pagination settings.
            |   **pageSize** (int): Page size [1,1000], default 100.
            |   **nextToken** (str): Pagination token from previous response.

        Keyword Args

        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, ``200``, with the settings.
            Response schema: ``GeneralInheritedSettingsListResponse``.
            | **settings** (object): General inherited settings.
            |   **budgetOptimization** (bool), **pacing** (bool),
            |     **targetingInheritance** (bool), **updatedAt** (str).
            | **nextToken** (str): Pagination token for next page.
            | **totalResults** (int): Total matching results.
        """
        headers = {'Accept': 'application/json'}
        headers['Content-Type'] = 'application/json'
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)