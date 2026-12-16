"""Bid adjustments /dsp/rules/adjustments.

Contract: Bid Adjustments 3.0. Eight operations over five paths: the rule, its
versions, and its ad group associations.

Everything but the two body-less association writes speaks
``vnd.dspbidadjuster.v<n>``, and the version goes in whole.

Three success codes: 200 on the create, the read and the list; 202 on the patch
and the two association writes, which are accepted rather than applied; and 200
with no body on the DELETE of the rule.
"""

from ad_api.base import Client, sp_endpoint, fill_query_params, ApiResponse, Utils


class DspBidAdjustments(Client):
    r"""Bid adjustments - /dsp/rules/adjustments

    Documentation: https://advertising.amazon.com/API/docs/en-us/dsp-bid-adjustments

    Manages bid adjustment rules and their ad group associations. Uses
    ``application/vnd.dspbidadjuster.v{version}+json`` media type.
    Requires ``Amazon-Advertising-API-ClientId``, ``Amazon-Advertising-API-Scope``,
    ``Amazon-Ads-AccountId``. ``selector`` chooses ``profile_id`` | ``account_id``.
    Create/read/list: **200**; Patch/associations: **202** accepted; Delete rule: **200** no body.
    """

    @sp_endpoint('/dsp/rules/adjustments', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def create_adjustment(self, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Creates a bid adjustment rule.

        Request Body [Required]
            Media type: ``application/vnd.dspbidadjuster.v{version}+json``
            | **name** (str): Rule name. [required]
            | **adjustmentType** (str): Adjustment type. Enum: [required]
            |   | ``TARGET``: Target-based adjustment.
            |   | ``PLACEMENT``: Placement-based adjustment.
            | **expression** (object): Targeting expression for the adjustment. [required]
            | **adjustmentValue** (float): Bid adjustment percentage (e.g., 0.25 for +25%). [required]
            | **state** (str): Rule state. Enum: ``ENABLED``, ``PAUSED``. [required]

        Keyword Args

        - ``version`` (str): media type version. Defaults to ``1``. [optional]
        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, ``200``, with the created rule.
            Response schema: ``BidAdjustmentRuleResponse``.
            | **adjustmentRuleId** (str): Created rule identifier.
            | **name** (str), **adjustmentType** (str), **expression** (object),
            | **adjustmentValue** (float), **state** (str), **versionId** (str).
            | **createdAt** (str), **updatedAt** (str).
        """
        media_type = 'application/vnd.dspbidadjuster.v' + version + '+json'
        headers = {'Accept': media_type}
        headers['Content-Type'] = media_type
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/rules/adjustments/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def list_adjustments(self, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Lists bid adjustment rules. Read only.

        Request Body [Optional]
            Media type: ``application/vnd.dspbidadjuster.v{version}+json``
            | **filters** (object): Filter criteria. [optional]
            |   **active** (bool): Filter by active status.
            |   **adjustmentType** (str): Filter by type (``TARGET``, ``PLACEMENT``).
            |   **includeRuleExpression** (bool): Include expression in response.
            | **pagination** (object): Pagination settings.
            |   **pageSize** (int): Page size [1,1000], default 100.
            |   **nextToken** (str): Pagination token from previous response.

        Keyword Args

        - ``version`` (str): media type version. Defaults to ``1``. [optional]
        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, ``200``, with the rules.
            Response schema: ``BidAdjustmentsListResponse``.
            | **rules** (list): Array of rule objects.
            |   Each: **adjustmentRuleId** (str), **name** (str), **adjustmentType** (str),
            |     **adjustmentValue** (float), **state** (str), **versionId** (str),
            |     **createdAt** (str), **updatedAt** (str).
            | **nextToken** (str): Pagination token for next page.
            | **totalResults** (int): Total matching results.
        """
        media_type = 'application/vnd.dspbidadjuster.v' + version + '+json'
        headers = {'Accept': media_type}
        headers['Content-Type'] = media_type
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/rules/adjustments/{}', method='GET',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def get_adjustment(self, adjustmentRuleId, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Reads one rule.

        Path Parameters
            | **adjustmentRuleId** (str): The rule identifier. [required]

        Query Parameters
            | **versionId** (str): Read a specific version of the rule. [optional]

        Keyword Args

        - ``version`` (str): media type version. Defaults to ``1``. [optional]
        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, ``200``, with the rule.
            Response schema: ``BidAdjustmentRuleResponse``.
            | **adjustmentRuleId** (str), **name** (str), **adjustmentType** (str),
            | **expression** (object), **adjustmentValue** (float), **state** (str),
            | **versionId** (str), **createdAt** (str), **updatedAt** (str).
        """
        media_type = 'application/vnd.dspbidadjuster.v' + version + '+json'
        headers = {'Accept': media_type}
        return self._request(fill_query_params(kwargs.pop('path'), adjustmentRuleId),
                             params=kwargs, headers=headers)

    @sp_endpoint('/dsp/rules/adjustments/{}', method='PATCH',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def update_adjustment(self, adjustmentRuleId, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Updates a rule. A PATCH answers 202: the change is accepted and applied
        asynchronously. The answer is ``application/json``, not the adjuster type.

        Path Parameters
            | **adjustmentRuleId** (str): The rule identifier. [required]

        Request Body [Required]
            Media type: ``application/vnd.dspbidadjuster.v{version}+json``
            | **name** (str): Rule name. [optional]
            | **expression** (object): Targeting expression. [optional]
            | **adjustmentValue** (float): Bid adjustment percentage. [optional]
            | **state** (str): Rule state. Enum: ``ENABLED``, ``PAUSED``. [optional]

        Keyword Args

        - ``version`` (str): media type version. Defaults to ``1``. [optional]
        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, **202 accepted**, in ``application/json``, not the adjuster type.
            Response schema: ``BidAdjustmentUpdateResponse``.
            | **adjustmentRuleId** (str), **status** (str): ``ACCEPTED``.
        """
        media_type = 'application/vnd.dspbidadjuster.v' + version + '+json'
        headers = {'Accept': media_type}
        headers['Content-Type'] = media_type
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path'), adjustmentRuleId),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/rules/adjustments/{}', method='DELETE',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def delete_adjustment(self, adjustmentRuleId, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Deletes a rule. Answers 200 with no body at all.

        Path Parameters
            | **adjustmentRuleId** (str): The rule identifier. [required]

        Keyword Args

        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, ``200``, with **no body**.
        """
        headers = {'Accept': 'application/json'}
        return self._request(fill_query_params(kwargs.pop('path'), adjustmentRuleId),
                             params=kwargs, headers=headers)

    @sp_endpoint('/dsp/rules/adjustments/{}/associations', method='PUT',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def associate_ad_group(self, adjustmentRuleId, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Associates the rule with an ad group.

        Path Parameters
            | **adjustmentRuleId** (str): The rule identifier. [required]

        Query Parameters
            | **adGroupId** (str): Ad group to associate. [required]

        Keyword Args

        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, **202 accepted**, with **no body**.
        """
        headers = {'Accept': 'application/json'}
        return self._request(fill_query_params(kwargs.pop('path'), adjustmentRuleId),
                             params=kwargs, headers=headers)

    @sp_endpoint('/dsp/rules/adjustments/{}/associations', method='DELETE',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def disassociate_ad_group(self, adjustmentRuleId, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Removes the rule from an ad group.

        Path Parameters
            | **adjustmentRuleId** (str): The rule identifier. [required]

        Query Parameters
            | **adGroupId** (str): Ad group to disassociate. [required]

        Keyword Args

        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, **202 accepted**, with **no body**.
        """
        headers = {'Accept': 'application/json'}
        return self._request(fill_query_params(kwargs.pop('path'), adjustmentRuleId),
                             params=kwargs, headers=headers)

    @sp_endpoint('/dsp/rules/adjustments/{}/associations/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def list_associations(self, adjustmentRuleId, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Lists the ad groups a rule is associated with. Read only.

        Path Parameters
            | **adjustmentRuleId** (str): The rule identifier. [required]

        Request Body [Optional]
            Media type: ``application/vnd.dspbidadjuster.v{version}+json``
            | **filters** (object): Filter criteria. [optional]
            |   **adGroupIdFilter** (object): Filter by ad group IDs.
            |     **adGroupIds** (list[str]): Array of ad group IDs.
            | **pagination** (object): Pagination settings.
            |   **pageSize** (int): Page size [1,1000], default 100.
            |   **nextToken** (str): Pagination token from previous response.

        Keyword Args

        - ``version`` (str): media type version. Defaults to ``1``. [optional]
        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, ``200``, with the associations.
            Response schema: ``BidAdjustmentAssociationsListResponse``.
            | **associations** (list): Array of association objects.
            |   Each: **adjustmentRuleId** (str), **adGroupId** (str),
            |     **associatedAt** (str), **status** (str).
            | **nextToken** (str): Pagination token for next page.
            | **totalResults** (int): Total matching results.
        """
        media_type = 'application/vnd.dspbidadjuster.v' + version + '+json'
        headers = {'Accept': media_type}
        headers['Content-Type'] = media_type
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path'), adjustmentRuleId),
                             data=body, params=kwargs, headers=headers)