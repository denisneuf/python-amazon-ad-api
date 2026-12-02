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
    """

    @sp_endpoint('/dsp/rules/adjustments', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def create_adjustment(self, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Creates a bid adjustment rule.

        Keyword Args

        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, ``200``, with the created rule.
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

        Query Params

        - ``active``, ``adjustmentType``, ``includeRuleExpression``. [optional]

        Keyword Args

        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, ``200``, with the rules.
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

        - ``adjustmentRuleId`` (str): the rule. [required]

        Query Params

        - ``versionId``: read a specific version of the rule. [optional]

        Keyword Args

        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, ``200``, with the rule.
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

        Keyword Args

        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, **202 accepted**, in ``application/json``, not the adjuster type.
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

        Query Params

        - ``adGroupId``. [optional]

        Answers 202: the association is queued.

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

        Query Params

        - ``adGroupId``. [optional]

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

        Keyword Args

        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, ``200``, with the associations.
        """
        media_type = 'application/vnd.dspbidadjuster.v' + version + '+json'
        headers = {'Accept': media_type}
        headers['Content-Type'] = media_type
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path'), adjustmentRuleId),
                             data=body, params=kwargs, headers=headers)
