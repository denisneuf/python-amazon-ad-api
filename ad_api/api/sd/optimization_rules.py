from ad_api.base import Client, sp_endpoint, fill_query_params, ApiResponse, Utils


class OptimizationRules(Client):
    @sp_endpoint('/sd/optimizationRules', method='GET', headers=['Amazon-Advertising-API-Scope'])
    def list_optimization_rules(self, **kwargs) -> ApiResponse:
        r"""
        list_optimization_rules(self, **kwargs) -> ApiResponse

        Gets a list of optimization rules.

            query **startIndex**:*integer* | Optional. 0-indexed record offset for the result set. Defaults to 0.

            query **count**:*integer* | Optional. Number of records to include in the paged response. Defaults to max page size.

            query **stateFilter**:*string* | Optional. The returned array is filtered to include only optimization rules with state set to one of the values in the specified comma-delimited list. Available values: enabled, paused [COMING LATER], enabled, paused [COMING LATER]. Default value : enabled.

            query **name**:*string* | Optional. The returned array includes only optimization rules with the specified name using an exact string match.

            query **optimizationRuleIdFilter**:*string* | Optional. The returned array is filtered to include only optimization rules associated with the optimization rule identifiers in the specified comma-delimited list. Maximum size limit 50.

            query **adGroupIdFilter**:*string* | Optional. The returned array is filtered to include only optimization rules associated with the ad group identifiers in the comma-delimited list. Maximum size limit 50.

        Returns:

            ApiResponse

        """
        return self._request(kwargs.pop('path'), params=kwargs)

    @sp_endpoint('/sd/optimizationRules', method='PUT', headers=['Amazon-Advertising-API-Scope'])
    def update_optimization_rules(self, **kwargs) -> ApiResponse:
        r"""
        update_optimization_rules(self, **kwargs) -> ApiResponse

        Updates one or more optimization rules.

        body: | REQUIRED {'description': 'An array of OptimizationRule objects. For each object, specify an optimization rule identifier and mutable fields with their updated values. The mutable fields are `ruleName`, `state`, and `ruleConditions`.'}

            | '**ruleId**': *string*, {'description': 'The identifier of the optimization rule.'}
            | '**ruleName**': *string*, {'description': 'The name of the optimization rule.'}
            | '**state**': *string*, {'description': 'The state of the optimization rule.', 'Enum': '[ enabled, paused [COMING LATER] ]'}
            | '**ruleConditions**': *array*, {'description': 'A list of rule conditions that define the advertiser\'s intent for the outcome of the rule. The rule uses \'AND\' logic to combine every condition in this list, and will validate the combination when the rule is created or updated.'}

        Returns:

            ApiResponse

        """
        return self._request(kwargs.pop('path'), data=Utils.convert_body(kwargs.pop('body'), False), params=kwargs)

    @sp_endpoint('/sd/optimizationRules', method='POST', headers=['Amazon-Advertising-API-Scope'])
    def create_optimization_rules(self, **kwargs) -> ApiResponse:
        r"""
        create_optimization_rules(self, **kwargs) -> ApiResponse

        Creates one or more optimization rules, also known as outcome optimizations.

        body: | REQUIRED {'description': 'An array of OptimizationRule objects. For each object, specify required fields and their values. Required fields are `state` and `ruleConditions`.'}

            | '**ruleName**': *string*, {'description': 'The name of the optimization rule.'}
            | '**state**': *string*, {'description': 'The state of the optimization rule.', 'Enum': '[ enabled, paused [COMING LATER] ]'}
            | '**ruleConditions**': *array*, {'description': 'A list of rule conditions that define the advertiser\'s intent for the outcome of the rule. The rule uses \'AND\' logic to combine every condition in this list, and will validate the combination when the rule is created or updated.'}

        Returns:

            ApiResponse

        """
        return self._request(kwargs.pop('path'), data=Utils.convert_body(kwargs.pop('body'), False), params=kwargs)

    @sp_endpoint('/sd/optimizationRules/{}', method='GET', headers=['Amazon-Advertising-API-Scope'])
    def get_optimization_rule(self, optimizationRuleId, **kwargs) -> ApiResponse:
        r"""
        get_optimization_rule(self, optimizationRuleId, **kwargs) -> ApiResponse

        Gets a requested optimization rule.

            path **optimizationRuleId**:*string* | REQUIRED | The identifier of the requested optimization rule.

        Returns:

            ApiResponse

        """
        return self._request(fill_query_params(kwargs.pop('path'), optimizationRuleId), params=kwargs)

    @sp_endpoint('/sd/adGroups/{}/optimizationRules', method='POST', headers=['Amazon-Advertising-API-Scope'])
    def associate_optimization_rules_with_ad_group(self, adGroupId, **kwargs) -> ApiResponse:
        r"""
        associate_optimization_rules_with_ad_group(self, adGroupId, **kwargs) -> ApiResponse

        Associate one or more optimization rules to an ad group specified by identifier.

            path **adGroupId**:*integer* | REQUIRED | The identifier of the ad group.

        body: | REQUIRED {'description': 'A list of optimization rule identifiers. Only one optimization rule identifier is currently supported per request.'}

            | '**optimizationRuleIds**': *array*, {'description': 'A list of optimization rule identifiers.', 'items': {'type': 'string'}}

        Returns:

            ApiResponse

        """
        return self._request(fill_query_params(kwargs.pop('path'), adGroupId), data=Utils.convert_body(kwargs.pop('body'), False), params=kwargs)

    @sp_endpoint('/sd/adGroups/{}/optimizationRules', method='GET', headers=['Amazon-Advertising-API-Scope'])
    def list_optimization_rules_for_ad_group(self, adGroupId, **kwargs) -> ApiResponse:
        r"""
        list_optimization_rules_for_ad_group(self, adGroupId, **kwargs) -> ApiResponse

        Gets a list of optimization rules associated to an adgroup specified by identifier.

            path **adGroupId**:*integer* | REQUIRED | The identifier of the ad group.

        Returns:

            ApiResponse

        """
        return self._request(fill_query_params(kwargs.pop('path'), adGroupId), params=kwargs)

    @sp_endpoint('/sd/adGroups/{}/optimizationRules/disassociate', method='POST', headers=['Amazon-Advertising-API-Scope'])
    def disassociate_optimization_rules_from_ad_group(self, adGroupId, **kwargs) -> ApiResponse:
        r"""
        disassociate_optimization_rules_from_ad_group(self, adGroupId, **kwargs) -> ApiResponse

        Disassociate one or more optimization rules from an ad group specified by identifier.

            path **adGroupId**:*integer* | REQUIRED | The identifier of the ad group.

        body: | REQUIRED {'description': 'A list of optimization rule identifiers. Only one optimization rule identifier is currently supported per request.'}

            | '**optimizationRuleIds**': *array*, {'description': 'A list of optimization rule identifiers.', 'items': {'type': 'string'}}

        Returns:

            ApiResponse

        """
        return self._request(fill_query_params(kwargs.pop('path'), adGroupId), data=Utils.convert_body(kwargs.pop('body'), False), params=kwargs)
