"""Targeting /dsp/v1/targets.

Contract: Amazon Ads DSP API Targets - V1 3.0, *Targeting* under *Campaign
management*. Four operations, all POST, all ``application/json``: create, the
two deletes, and the read.

Here **all three headers are required**, including ``Scope``:
``Amazon-Advertising-API-ClientId``, ``Amazon-Advertising-API-Scope`` and
``Amazon-Ads-AccountId``.

The create and the two deletes answer 207. ``list`` answers 200.
"""

from ad_api.base import Client, sp_endpoint, fill_query_params, ApiResponse, Utils


class DspTargeting(Client):
    r"""Targeting - /dsp/v1/targets

    Documentation: https://advertising.amazon.com/API/docs/en-us/dsp-universal-targeting

    Manages ad group targeting (create, delete by ID, delete by object, list).
    Uses plain ``application/json``. Requires all three headers:
    ``Amazon-Advertising-API-ClientId``, ``Amazon-Advertising-API-Scope``,
    ``Amazon-Ads-AccountId``. ``selector`` chooses ``profile_id`` | ``account_id``.
    Writes return **207** multi-status; list returns **200**.
    """

    @sp_endpoint('/dsp/v1/targets', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def create_targets(self, **kwargs) -> ApiResponse:
        r"""
        Creates targets on an ad group.

        Request Body [Required]
            Media type: ``application/json``
            | **targets** (list[object]): Array of target objects to create. [required]
            |   Each object:
            |   | **adGroupId** (str): Parent ad group identifier. [required]
            |   | **targetType** (str): Target type. Enum: [required]
            |     | ``EXPRESSION``: Expression targeting.
            |     | ``KEYWORD``: Keyword targeting.
            |     | ``ASIN``: ASIN targeting.
            |     | ``CATEGORY``: Category targeting.
            |     | ``PRODUCT``: Product targeting.
            |     | ``AUDIENCE``: Audience targeting.
            |   | **expression** (object): Target expression (for EXPRESSION type). [conditional]
            |   | **keyword** (object): Keyword details (for KEYWORD type). [conditional]
            |   | **asin** (object): ASIN details (for ASIN type). [conditional]
            |   | **bid** (object): Bid override. [optional]
            |   |   **amount** (float), **currency** (str).
            |   | **state** (str): Target state. Enum: ``ENABLED``, ``PAUSED``, ``ARCHIVED``. [required]

        Keyword Args

        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, **207** multi-status, one per target.
            Response schema: ``TargetsCreateResponse``.
            | **targets** (list): Array of target results.
            |   Each: **targetId** (str), **status** (str), **errors** (list).
            | **requestId** (str): Request identifier.
        """
        headers = {'Accept': 'application/json'}
        headers['Content-Type'] = 'application/json'
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/v1/targets/delete', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def delete_targets(self, **kwargs) -> ApiResponse:
        r"""
        Deletes targets by id. A POST with ``/delete``: the ids go in the body.

        Request Body [Required]
            Media type: ``application/json``
            | **targetIds** (list[str]): Target identifiers to delete. [required]

        Keyword Args

        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, **207** multi-status.
            Response schema: ``TargetsDeleteResponse``.
            | **targets** (list): Array of deletion results.
            |   Each: **targetId** (str), **status** (str), **errors** (list).
            | **requestId** (str): Request identifier.
        """
        headers = {'Accept': 'application/json'}
        headers['Content-Type'] = 'application/json'
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/v1/targets/deleteByObject', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def delete_targets_by_object(self, **kwargs) -> ApiResponse:
        r"""
        Deletes targets by the object they point at, not by id. Use this one when
        what you have is the target expression and not its id.

        Request Body [Required]
            Media type: ``application/json``
            | **targets** (list[object]): Array of target objects to match for deletion. [required]
            |   Each object:
            |   | **adGroupId** (str): Parent ad group identifier. [required]
            |   | **targetType** (str): Target type. Enum: [required]
            |     | ``EXPRESSION``, ``KEYWORD``, ``ASIN``, ``CATEGORY``, ``PRODUCT``, ``AUDIENCE``.
            |   | **expression** (object): Target expression (for EXPRESSION type). [conditional]
            |   | **keyword** (object): Keyword details (for KEYWORD type). [conditional]
            |   | **asin** (object): ASIN details (for ASIN type). [conditional]

        Keyword Args

        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, **207** multi-status.
            Response schema: ``TargetsDeleteByObjectResponse``.
            | **targets** (list): Array of deletion results.
            |   Each: **targetId** (str), **status** (str), **errors** (list).
            | **requestId** (str): Request identifier.
        """
        headers = {'Accept': 'application/json'}
        headers['Content-Type'] = 'application/json'
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/v1/targets/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def list_targets(self, **kwargs) -> ApiResponse:
        r"""
        Lists targets. Read only, POST because the filter goes in the body.

        Request Body [Optional]
            Media type: ``application/json``
            | **filters** (object): Filter criteria. [optional]
            |   **targetIdFilter** (object): Filter by target IDs.
            |     **targetIds** (list[str]): Array of target IDs.
            |   **adGroupIdFilter** (object): Filter by parent ad group IDs.
            |     **adGroupIds** (list[str]): Array of ad group IDs.
            |   **targetTypeFilter** (object): Filter by target type.
            |     **types** (list[str]): Array of target types.
            |   **stateFilter** (object): Filter by target state.
            |     **states** (list[str]): Array of states (``ENABLED``, ``PAUSED``, ``ARCHIVED``).
            | **sort** (object): Sort configuration.
            |   **field** (str): Sort field (``createdAt``, ``updatedAt``).
            |   **order** (str): Sort order (``ASC``, ``DESC``).
            | **pagination** (object): Pagination settings.
            |   **pageSize** (int): Page size [1,1000], default 100.
            |   **nextToken** (str): Pagination token from previous response.

        Keyword Args

        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, ``200``, with the targets.
            Response schema: ``TargetsListResponse``.
            | **targets** (list): Array of target objects.
            |   Each: **targetId** (str), **adGroupId** (str), **targetType** (str),
            |     **expression** (object), **keyword** (object), **asin** (object),
            |     **bid** (object), **state** (str), **createdAt** (str), **updatedAt** (str).
            | **nextToken** (str): Pagination token for next page.
            | **totalResults** (int): Total matching results.
        """
        headers = {'Accept': 'application/json'}
        headers['Content-Type'] = 'application/json'
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)