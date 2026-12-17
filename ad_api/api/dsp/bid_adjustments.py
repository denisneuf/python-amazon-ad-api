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

        **version** (str): Media type version (default: "1") [optional]

        **selector** (str): ``profile_id`` or ``account_id`` [optional]

        Request Body [Required]
            Media type: ``application/vnd.dspbidadjuster.v{version}+json``

            .. list-table::
               :header-rows: 1
               :widths: 20 20 10 50

               * - Field
                 - Type
                 - Required
                 - Description
               * - **name**
                 - str
                 - **Yes**
                 - Rule name.
               * - **adjustmentType**
                 - str
                 - **Yes**
                 - Adjustment type. Enum: ``TARGET`` (target-based), ``PLACEMENT`` (placement-based).
               * - **expression**
                 - object
                 - **Yes**
                 - Targeting expression for the adjustment.
               * - **adjustmentValue**
                 - float
                 - **Yes**
                 - Bid adjustment percentage (e.g., 0.25 for +25%).
               * - **state**
                 - str
                 - **Yes**
                 - Rule state. Enum: ``ENABLED``, ``PAUSED``.

        Returns
            ApiResponse: ``200``. Response media type: ``application/vnd.dspbidadjuster.v{version}+json``.

            .. list-table::
               :header-rows: 1
               :widths: 20 20 60

               * - Field
                 - Type
                 - Description
               * - **adjustmentRuleId**
                 - str
                 - Created rule identifier.
               * - **name**
                 - str
                 - Rule name.
               * - **adjustmentType**
                 - str
                 - Adjustment type.
               * - **expression**
                 - object
                 - Targeting expression.
               * - **adjustmentValue**
                 - float
                 - Bid adjustment percentage.
               * - **state**
                 - str
                 - Rule state.
               * - **versionId**
                 - str
                 - Version identifier.
               * - **createdAt**
                 - str
                 - ISO 8601 creation timestamp.
               * - **updatedAt**
                 - str
                 - ISO 8601 last update timestamp.

        Error responses: ``400``, ``401``, ``403``, ``429``, ``500`` as application/json Error object.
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

        **version** (str): Media type version (default: "1") [optional]

        **selector** (str): ``profile_id`` or ``account_id`` [optional]

        Request Body [Optional]
            Media type: ``application/vnd.dspbidadjuster.v{version}+json``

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
               * - **filters.active**
                 - bool
                 - No
                 - Filter by active status.
               * - **filters.adjustmentType**
                 - str
                 - No
                 - Filter by type (``TARGET``, ``PLACEMENT``).
               * - **filters.includeRuleExpression**
                 - bool
                 - No
                 - Include expression in response.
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
            ApiResponse: ``200``. Response media type: ``application/vnd.dspbidadjuster.v{version}+json``.

            .. list-table::
               :header-rows: 1
               :widths: 20 20 60

               * - Field
                 - Type
                 - Description
               * - **rules**
                 - list
                 - Array of rule objects.
               * - **rules[].adjustmentRuleId**
                 - str
                 - Rule identifier.
               * - **rules[].name**
                 - str
                 - Rule name.
               * - **rules[].adjustmentType**
                 - str
                 - Adjustment type.
               * - **rules[].adjustmentValue**
                 - float
                 - Bid adjustment percentage.
               * - **rules[].state**
                 - str
                 - Rule state.
               * - **rules[].versionId**
                 - str
                 - Version identifier.
               * - **rules[].createdAt**
                 - str
                 - ISO 8601 creation timestamp.
               * - **rules[].updatedAt**
                 - str
                 - ISO 8601 last update timestamp.
               * - **nextToken**
                 - str
                 - Pagination token for next page.
               * - **totalResults**
                 - int
                 - Total matching results.

        Error responses: ``400``, ``401``, ``403``, ``429``, ``500`` as application/json Error object.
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

        **adjustmentRuleId** (str): The rule identifier (path parameter, required)

        **version** (str): Media type version (default: "1") [optional]

        **selector** (str): ``profile_id`` or ``account_id`` [optional]

        Query Parameters
            - **versionId** (str): Read a specific version of the rule. [optional]

        Returns
            ApiResponse: ``200``. Response media type: ``application/vnd.dspbidadjuster.v{version}+json``.

            .. list-table::
               :header-rows: 1
               :widths: 20 20 60

               * - Field
                 - Type
                 - Description
               * - **adjustmentRuleId**
                 - str
                 - Rule identifier.
               * - **name**
                 - str
                 - Rule name.
               * - **adjustmentType**
                 - str
                 - Adjustment type.
               * - **expression**
                 - object
                 - Targeting expression.
               * - **adjustmentValue**
                 - float
                 - Bid adjustment percentage.
               * - **state**
                 - str
                 - Rule state.
               * - **versionId**
                 - str
                 - Version identifier.
               * - **createdAt**
                 - str
                 - ISO 8601 creation timestamp.
               * - **updatedAt**
                 - str
                 - ISO 8601 last update timestamp.

        Error responses: ``400``, ``401``, ``403``, ``404``, ``429``, ``500`` as application/json Error object.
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

        **adjustmentRuleId** (str): The rule identifier (path parameter, required)

        **version** (str): Media type version (default: "1") [optional]

        **selector** (str): ``profile_id`` or ``account_id`` [optional]

        Request Body [Required]
            Media type: ``application/vnd.dspbidadjuster.v{version}+json``

            .. list-table::
               :header-rows: 1
               :widths: 20 20 10 50

               * - Field
                 - Type
                 - Required
                 - Description
               * - **name**
                 - str
                 - No
                 - Rule name.
               * - **expression**
                 - object
                 - No
                 - Targeting expression.
               * - **adjustmentValue**
                 - float
                 - No
                 - Bid adjustment percentage.
               * - **state**
                 - str
                 - No
                 - Rule state. Enum: ``ENABLED``, ``PAUSED``.

        Returns
            ApiResponse: **202 accepted**, in ``application/json``.

            .. list-table::
               :header-rows: 1
               :widths: 20 20 60

               * - Field
                 - Type
                 - Description
               * - **adjustmentRuleId**
                 - str
                 - Rule identifier.
               * - **status**
                 - str
                 - Update status (``ACCEPTED``).

        Error responses: ``400``, ``401``, ``403``, ``404``, ``429``, ``500`` as application/json Error object.
        """
        media_type = 'application/vnd.dspbidadjuster.v' + version + '+json'
        headers = {'Accept': media_type}
        headers['Content-Type'] = media_type
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path'), adjustmentRuleId),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/rules/adjustments/{}', method='DELETE',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def delete_adjustment(self, adjustmentRuleId, **kwargs) -> ApiResponse:
        r"""
        Deletes a rule. Answers 200 with no body at all.

        **adjustmentRuleId** (str): The rule identifier (path parameter, required)

        **selector** (str): ``profile_id`` or ``account_id`` [optional]

        Returns
            ApiResponse: ``200``, with **no body**.

        Error responses: ``400``, ``401``, ``403``, ``404``, ``429``, ``500`` as application/json Error object.
        """
        headers = {'Accept': 'application/json'}
        return self._request(fill_query_params(kwargs.pop('path'), adjustmentRuleId),
                             params=kwargs, headers=headers)

    @sp_endpoint('/dsp/rules/adjustments/{}/associations', method='PUT',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def associate_ad_group(self, adjustmentRuleId, **kwargs) -> ApiResponse:
        r"""
        Associates the rule with an ad group.

        **adjustmentRuleId** (str): The rule identifier (path parameter, required)

        **selector** (str): ``profile_id`` or ``account_id`` [optional]

        Query Parameters
            - **adGroupId** (str): Ad group to associate. [required]

        Returns
            ApiResponse: **202 accepted**, with **no body**.

        Error responses: ``400``, ``401``, ``403``, ``404``, ``429``, ``500`` as application/json Error object.
        """
        headers = {'Accept': 'application/json'}
        return self._request(fill_query_params(kwargs.pop('path'), adjustmentRuleId),
                             params=kwargs, headers=headers)

    @sp_endpoint('/dsp/rules/adjustments/{}/associations', method='DELETE',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def disassociate_ad_group(self, adjustmentRuleId, **kwargs) -> ApiResponse:
        r"""
        Removes the rule from an ad group.

        **adjustmentRuleId** (str): The rule identifier (path parameter, required)

        **selector** (str): ``profile_id`` or ``account_id`` [optional]

        Query Parameters
            - **adGroupId** (str): Ad group to disassociate. [required]

        Returns
            ApiResponse: **202 accepted**, with **no body**.

        Error responses: ``400``, ``401``, ``403``, ``404``, ``429``, ``500`` as application/json Error object.
        """
        headers = {'Accept': 'application/json'}
        return self._request(fill_query_params(kwargs.pop('path'), adjustmentRuleId),
                             params=kwargs, headers=headers)

    @sp_endpoint('/dsp/rules/adjustments/{}/associations/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def list_associations(self, adjustmentRuleId, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Lists the ad groups a rule is associated with. Read only.

        **adjustmentRuleId** (str): The rule identifier (path parameter, required)

        **version** (str): Media type version (default: "1") [optional]

        **selector** (str): ``profile_id`` or ``account_id`` [optional]

        Request Body [Optional]
            Media type: ``application/vnd.dspbidadjuster.v{version}+json``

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
                 - Filter by ad group IDs.
               * - **filters.adGroupIdFilter.adGroupIds**
                 - list[str]
                 - No
                 - Array of ad group IDs.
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
            ApiResponse: ``200``. Response media type: ``application/vnd.dspbidadjuster.v{version}+json``.

            .. list-table::
               :header-rows: 1
               :widths: 20 20 60

               * - Field
                 - Type
                 - Description
               * - **associations**
                 - list
                 - Array of association objects.
               * - **associations[].adjustmentRuleId**
                 - str
                 - Rule identifier.
               * - **associations[].adGroupId**
                 - str
                 - Ad group identifier.
               * - **associations[].associatedAt**
                 - str
                 - ISO 8601 association timestamp.
               * - **associations[].status**
                 - str
                 - Association status.
               * - **nextToken**
                 - str
                 - Pagination token for next page.
               * - **totalResults**
                 - int
                 - Total matching results.

        Error responses: ``400``, ``401``, ``403``, ``429``, ``500`` as application/json Error object.
        """
        media_type = 'application/vnd.dspbidadjuster.v' + version + '+json'
        headers = {'Accept': media_type}
        headers['Content-Type'] = media_type
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path'), adjustmentRuleId),
                             data=body, params=kwargs, headers=headers)