"""Plan management /mediaPlan/v1.

Contract: Media Planning API 3.0, the *Plan management (closed beta)* family.
Thirty-five routes under ``/mediaPlan/v1``, plain ``application/json`` in body
and answer, grouped by resource.

Six resources carry a full CRUD: ``mediaPlans``, ``planningItems``, ``targets``,
``marketingGoals``, ``audienceOpportunities`` and ``budgetAllocations``. Each has
``POST`` to create, ``PUT`` to update, ``POST .../delete`` to delete,
``POST .../list`` and ``GET .../{id}``.

Five are read only: ``audienceSizes``, ``behavioralInsights``,
``demographicInsights``, ``trafficInsights`` and ``performanceForecasts``, with
``list`` and ``get``. One more route exports media plans.

Delete is a **POST to ``/delete``**, not an HTTP ``DELETE``, and create and
update live on the **same path** with different verbs.

The contract is a **closed beta** and this account is not in it: every route
answers ``401 Unauthorized exception while handling 3P Request: Unauthorized``.
Code follows the contract route by route; no route of this family has answered
``200`` here.

Headers: the contract lists ``Amazon-Ads-AccountId``,
``Amazon-Ads-Manager-AccountId``, ``Amazon-Advertising-API-ClientId``,
``Amazon-Advertising-API-Scope`` and ``editToken``, all optional. The client
sends the scope from the account. ``editToken`` is the one header a caller may
need to add, and the methods take it as ``edit_token=``.
"""

from ad_api.base import Client, sp_endpoint, fill_query_params, ApiResponse, Utils


class MediaPlan(Client):
    r"""Plan management - /mediaPlan/v1

    Documentation: https://advertising.amazon.com/API/docs/en-us/plan-management

    .. deprecated:: 2.3.0

        Closed beta. Not a retirement: the routes exist and answer, but only to
        accounts with access.
    """

    @sp_endpoint('/mediaPlan/v1/mediaPlans/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope',
                          'Amazon-Ads-AccountId',
                          'Amazon-Advertising-API-Manager-Account'])
    def list_media_plans(self, **kwargs) -> ApiResponse:
        r"""
        Lists Media Plans. Read only.

        Request Body
            The list body the contract publishes for this resource.

        Keyword Args

        - ``edit_token`` (str): value for the ``editToken`` header. [optional]
        - ``selector`` (str): ``'profile_id'``, ``'account_id'`` or
          ``'manager_account_id'``; decides which identity header travels.
          Defaults to the scope. [optional]

        Returns
            ApiResponse with the list.
        """
        headers = {'Accept': 'application/json',
                   'Content-Type': 'application/json'}
        edit_token = kwargs.pop('edit_token', None)
        if edit_token:
            headers['editToken'] = edit_token
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path')),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/mediaPlan/v1/mediaPlans/{}', method='GET',
                 headers=['Amazon-Advertising-API-Scope',
                          'Amazon-Ads-AccountId',
                          'Amazon-Advertising-API-Manager-Account'])
    def get_media_plan(self, mediaPlanId, **kwargs) -> ApiResponse:
        r"""
        Gets one of Media Plans by id. Read only.

        Path Parameters

        - ``mediaPlanId`` (str): the id. [required]

        Keyword Args

        - ``edit_token`` (str): value for the ``editToken`` header. [optional]
        - ``selector`` (str): ``'profile_id'``, ``'account_id'`` or
          ``'manager_account_id'``; decides which identity header travels.
          Defaults to the scope. [optional]

        Returns
            ApiResponse with the resource.
        """
        headers = {'Accept': 'application/json'}
        edit_token = kwargs.pop('edit_token', None)
        if edit_token:
            headers['editToken'] = edit_token
        return self._request(fill_query_params(kwargs.pop('path'), mediaPlanId),
                             params=kwargs, headers=headers)

    @sp_endpoint('/mediaPlan/v1/mediaPlans', method='POST',
                 headers=['Amazon-Advertising-API-Scope',
                          'Amazon-Ads-AccountId',
                          'Amazon-Advertising-API-Manager-Account'])
    def create_media_plan(self, **kwargs) -> ApiResponse:
        r"""
        Creates Media Plans.

        Request Body [Required]
            The create body the contract publishes for this resource.

        Keyword Args

        - ``edit_token`` (str): value for the ``editToken`` header. [optional]
        - ``selector`` (str): ``'profile_id'``, ``'account_id'`` or
          ``'manager_account_id'``; decides which identity header travels.
          Defaults to the scope. [optional]

        Returns
            ApiResponse with the created resource.
        """
        headers = {'Accept': 'application/json',
                   'Content-Type': 'application/json'}
        edit_token = kwargs.pop('edit_token', None)
        if edit_token:
            headers['editToken'] = edit_token
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path')),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/mediaPlan/v1/mediaPlans', method='PUT',
                 headers=['Amazon-Advertising-API-Scope',
                          'Amazon-Ads-AccountId',
                          'Amazon-Advertising-API-Manager-Account'])
    def update_media_plan(self, **kwargs) -> ApiResponse:
        r"""
        Updates Media Plans.

        Request Body [Required]
            The update body the contract publishes for this resource.

        Keyword Args

        - ``edit_token`` (str): value for the ``editToken`` header. [optional]
        - ``selector`` (str): ``'profile_id'``, ``'account_id'`` or
          ``'manager_account_id'``; decides which identity header travels.
          Defaults to the scope. [optional]

        Returns
            ApiResponse with the updated resource.
        """
        headers = {'Accept': 'application/json',
                   'Content-Type': 'application/json'}
        edit_token = kwargs.pop('edit_token', None)
        if edit_token:
            headers['editToken'] = edit_token
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path')),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/mediaPlan/v1/mediaPlans/delete', method='POST',
                 headers=['Amazon-Advertising-API-Scope',
                          'Amazon-Ads-AccountId',
                          'Amazon-Advertising-API-Manager-Account'])
    def delete_media_plans(self, **kwargs) -> ApiResponse:
        r"""
        Deletes Media Plans. It is a ``POST`` to ``/delete``, not an HTTP
        ``DELETE``.

        Request Body [Required]
            The delete body the contract publishes for this resource.

        Keyword Args

        - ``edit_token`` (str): value for the ``editToken`` header. [optional]
        - ``selector`` (str): ``'profile_id'``, ``'account_id'`` or
          ``'manager_account_id'``; decides which identity header travels.
          Defaults to the scope. [optional]

        Returns
            ApiResponse with the outcome.
        """
        headers = {'Accept': 'application/json',
                   'Content-Type': 'application/json'}
        edit_token = kwargs.pop('edit_token', None)
        if edit_token:
            headers['editToken'] = edit_token
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path')),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/mediaPlan/v1/planningItems/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope',
                          'Amazon-Ads-AccountId',
                          'Amazon-Advertising-API-Manager-Account'])
    def list_planning_items(self, **kwargs) -> ApiResponse:
        r"""
        Lists Planning Items. Read only.

        Request Body
            The list body the contract publishes for this resource.

        Keyword Args

        - ``edit_token`` (str): value for the ``editToken`` header. [optional]
        - ``selector`` (str): ``'profile_id'``, ``'account_id'`` or
          ``'manager_account_id'``; decides which identity header travels.
          Defaults to the scope. [optional]

        Returns
            ApiResponse with the list.
        """
        headers = {'Accept': 'application/json',
                   'Content-Type': 'application/json'}
        edit_token = kwargs.pop('edit_token', None)
        if edit_token:
            headers['editToken'] = edit_token
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path')),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/mediaPlan/v1/planningItems/{}', method='GET',
                 headers=['Amazon-Advertising-API-Scope',
                          'Amazon-Ads-AccountId',
                          'Amazon-Advertising-API-Manager-Account'])
    def get_planning_item(self, planningItemId, **kwargs) -> ApiResponse:
        r"""
        Gets one of Planning Items by id. Read only.

        Path Parameters

        - ``planningItemId`` (str): the id. [required]

        Keyword Args

        - ``edit_token`` (str): value for the ``editToken`` header. [optional]
        - ``selector`` (str): ``'profile_id'``, ``'account_id'`` or
          ``'manager_account_id'``; decides which identity header travels.
          Defaults to the scope. [optional]

        Returns
            ApiResponse with the resource.
        """
        headers = {'Accept': 'application/json'}
        edit_token = kwargs.pop('edit_token', None)
        if edit_token:
            headers['editToken'] = edit_token
        return self._request(fill_query_params(kwargs.pop('path'), planningItemId),
                             params=kwargs, headers=headers)

    @sp_endpoint('/mediaPlan/v1/planningItems', method='POST',
                 headers=['Amazon-Advertising-API-Scope',
                          'Amazon-Ads-AccountId',
                          'Amazon-Advertising-API-Manager-Account'])
    def create_planning_item(self, **kwargs) -> ApiResponse:
        r"""
        Creates Planning Items.

        Request Body [Required]
            The create body the contract publishes for this resource.

        Keyword Args

        - ``edit_token`` (str): value for the ``editToken`` header. [optional]
        - ``selector`` (str): ``'profile_id'``, ``'account_id'`` or
          ``'manager_account_id'``; decides which identity header travels.
          Defaults to the scope. [optional]

        Returns
            ApiResponse with the created resource.
        """
        headers = {'Accept': 'application/json',
                   'Content-Type': 'application/json'}
        edit_token = kwargs.pop('edit_token', None)
        if edit_token:
            headers['editToken'] = edit_token
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path')),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/mediaPlan/v1/planningItems', method='PUT',
                 headers=['Amazon-Advertising-API-Scope',
                          'Amazon-Ads-AccountId',
                          'Amazon-Advertising-API-Manager-Account'])
    def update_planning_item(self, **kwargs) -> ApiResponse:
        r"""
        Updates Planning Items.

        Request Body [Required]
            The update body the contract publishes for this resource.

        Keyword Args

        - ``edit_token`` (str): value for the ``editToken`` header. [optional]
        - ``selector`` (str): ``'profile_id'``, ``'account_id'`` or
          ``'manager_account_id'``; decides which identity header travels.
          Defaults to the scope. [optional]

        Returns
            ApiResponse with the updated resource.
        """
        headers = {'Accept': 'application/json',
                   'Content-Type': 'application/json'}
        edit_token = kwargs.pop('edit_token', None)
        if edit_token:
            headers['editToken'] = edit_token
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path')),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/mediaPlan/v1/planningItems/delete', method='POST',
                 headers=['Amazon-Advertising-API-Scope',
                          'Amazon-Ads-AccountId',
                          'Amazon-Advertising-API-Manager-Account'])
    def delete_planning_items(self, **kwargs) -> ApiResponse:
        r"""
        Deletes Planning Items. It is a ``POST`` to ``/delete``, not an HTTP
        ``DELETE``.

        Request Body [Required]
            The delete body the contract publishes for this resource.

        Keyword Args

        - ``edit_token`` (str): value for the ``editToken`` header. [optional]
        - ``selector`` (str): ``'profile_id'``, ``'account_id'`` or
          ``'manager_account_id'``; decides which identity header travels.
          Defaults to the scope. [optional]

        Returns
            ApiResponse with the outcome.
        """
        headers = {'Accept': 'application/json',
                   'Content-Type': 'application/json'}
        edit_token = kwargs.pop('edit_token', None)
        if edit_token:
            headers['editToken'] = edit_token
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path')),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/mediaPlan/v1/targets/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope',
                          'Amazon-Ads-AccountId',
                          'Amazon-Advertising-API-Manager-Account'])
    def list_targets(self, **kwargs) -> ApiResponse:
        r"""
        Lists Targets. Read only.

        Request Body
            The list body the contract publishes for this resource.

        Keyword Args

        - ``edit_token`` (str): value for the ``editToken`` header. [optional]
        - ``selector`` (str): ``'profile_id'``, ``'account_id'`` or
          ``'manager_account_id'``; decides which identity header travels.
          Defaults to the scope. [optional]

        Returns
            ApiResponse with the list.
        """
        headers = {'Accept': 'application/json',
                   'Content-Type': 'application/json'}
        edit_token = kwargs.pop('edit_token', None)
        if edit_token:
            headers['editToken'] = edit_token
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path')),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/mediaPlan/v1/targets/{}', method='GET',
                 headers=['Amazon-Advertising-API-Scope',
                          'Amazon-Ads-AccountId',
                          'Amazon-Advertising-API-Manager-Account'])
    def get_target(self, targetId, **kwargs) -> ApiResponse:
        r"""
        Gets one of Targets by id. Read only.

        Path Parameters

        - ``targetId`` (str): the id. [required]

        Keyword Args

        - ``edit_token`` (str): value for the ``editToken`` header. [optional]
        - ``selector`` (str): ``'profile_id'``, ``'account_id'`` or
          ``'manager_account_id'``; decides which identity header travels.
          Defaults to the scope. [optional]

        Returns
            ApiResponse with the resource.
        """
        headers = {'Accept': 'application/json'}
        edit_token = kwargs.pop('edit_token', None)
        if edit_token:
            headers['editToken'] = edit_token
        return self._request(fill_query_params(kwargs.pop('path'), targetId),
                             params=kwargs, headers=headers)

    @sp_endpoint('/mediaPlan/v1/targets', method='POST',
                 headers=['Amazon-Advertising-API-Scope',
                          'Amazon-Ads-AccountId',
                          'Amazon-Advertising-API-Manager-Account'])
    def create_target(self, **kwargs) -> ApiResponse:
        r"""
        Creates Targets.

        Request Body [Required]
            The create body the contract publishes for this resource.

        Keyword Args

        - ``edit_token`` (str): value for the ``editToken`` header. [optional]
        - ``selector`` (str): ``'profile_id'``, ``'account_id'`` or
          ``'manager_account_id'``; decides which identity header travels.
          Defaults to the scope. [optional]

        Returns
            ApiResponse with the created resource.
        """
        headers = {'Accept': 'application/json',
                   'Content-Type': 'application/json'}
        edit_token = kwargs.pop('edit_token', None)
        if edit_token:
            headers['editToken'] = edit_token
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path')),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/mediaPlan/v1/targets', method='PUT',
                 headers=['Amazon-Advertising-API-Scope',
                          'Amazon-Ads-AccountId',
                          'Amazon-Advertising-API-Manager-Account'])
    def update_target(self, **kwargs) -> ApiResponse:
        r"""
        Updates Targets.

        Request Body [Required]
            The update body the contract publishes for this resource.

        Keyword Args

        - ``edit_token`` (str): value for the ``editToken`` header. [optional]
        - ``selector`` (str): ``'profile_id'``, ``'account_id'`` or
          ``'manager_account_id'``; decides which identity header travels.
          Defaults to the scope. [optional]

        Returns
            ApiResponse with the updated resource.
        """
        headers = {'Accept': 'application/json',
                   'Content-Type': 'application/json'}
        edit_token = kwargs.pop('edit_token', None)
        if edit_token:
            headers['editToken'] = edit_token
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path')),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/mediaPlan/v1/targets/delete', method='POST',
                 headers=['Amazon-Advertising-API-Scope',
                          'Amazon-Ads-AccountId',
                          'Amazon-Advertising-API-Manager-Account'])
    def delete_targets(self, **kwargs) -> ApiResponse:
        r"""
        Deletes Targets. It is a ``POST`` to ``/delete``, not an HTTP
        ``DELETE``.

        Request Body [Required]
            The delete body the contract publishes for this resource.

        Keyword Args

        - ``edit_token`` (str): value for the ``editToken`` header. [optional]
        - ``selector`` (str): ``'profile_id'``, ``'account_id'`` or
          ``'manager_account_id'``; decides which identity header travels.
          Defaults to the scope. [optional]

        Returns
            ApiResponse with the outcome.
        """
        headers = {'Accept': 'application/json',
                   'Content-Type': 'application/json'}
        edit_token = kwargs.pop('edit_token', None)
        if edit_token:
            headers['editToken'] = edit_token
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path')),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/mediaPlan/v1/marketingGoals/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope',
                          'Amazon-Ads-AccountId',
                          'Amazon-Advertising-API-Manager-Account'])
    def list_marketing_goals(self, **kwargs) -> ApiResponse:
        r"""
        Lists Marketing Goals. Read only.

        Request Body
            The list body the contract publishes for this resource.

        Keyword Args

        - ``edit_token`` (str): value for the ``editToken`` header. [optional]
        - ``selector`` (str): ``'profile_id'``, ``'account_id'`` or
          ``'manager_account_id'``; decides which identity header travels.
          Defaults to the scope. [optional]

        Returns
            ApiResponse with the list.
        """
        headers = {'Accept': 'application/json',
                   'Content-Type': 'application/json'}
        edit_token = kwargs.pop('edit_token', None)
        if edit_token:
            headers['editToken'] = edit_token
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path')),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/mediaPlan/v1/marketingGoals/{}', method='GET',
                 headers=['Amazon-Advertising-API-Scope',
                          'Amazon-Ads-AccountId',
                          'Amazon-Advertising-API-Manager-Account'])
    def get_marketing_goal(self, marketingGoalId, **kwargs) -> ApiResponse:
        r"""
        Gets one of Marketing Goals by id. Read only.

        Path Parameters

        - ``marketingGoalId`` (str): the id. [required]

        Keyword Args

        - ``edit_token`` (str): value for the ``editToken`` header. [optional]
        - ``selector`` (str): ``'profile_id'``, ``'account_id'`` or
          ``'manager_account_id'``; decides which identity header travels.
          Defaults to the scope. [optional]

        Returns
            ApiResponse with the resource.
        """
        headers = {'Accept': 'application/json'}
        edit_token = kwargs.pop('edit_token', None)
        if edit_token:
            headers['editToken'] = edit_token
        return self._request(fill_query_params(kwargs.pop('path'), marketingGoalId),
                             params=kwargs, headers=headers)

    @sp_endpoint('/mediaPlan/v1/marketingGoals', method='POST',
                 headers=['Amazon-Advertising-API-Scope',
                          'Amazon-Ads-AccountId',
                          'Amazon-Advertising-API-Manager-Account'])
    def create_marketing_goal(self, **kwargs) -> ApiResponse:
        r"""
        Creates Marketing Goals.

        Request Body [Required]
            The create body the contract publishes for this resource.

        Keyword Args

        - ``edit_token`` (str): value for the ``editToken`` header. [optional]
        - ``selector`` (str): ``'profile_id'``, ``'account_id'`` or
          ``'manager_account_id'``; decides which identity header travels.
          Defaults to the scope. [optional]

        Returns
            ApiResponse with the created resource.
        """
        headers = {'Accept': 'application/json',
                   'Content-Type': 'application/json'}
        edit_token = kwargs.pop('edit_token', None)
        if edit_token:
            headers['editToken'] = edit_token
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path')),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/mediaPlan/v1/marketingGoals', method='PUT',
                 headers=['Amazon-Advertising-API-Scope',
                          'Amazon-Ads-AccountId',
                          'Amazon-Advertising-API-Manager-Account'])
    def update_marketing_goal(self, **kwargs) -> ApiResponse:
        r"""
        Updates Marketing Goals.

        Request Body [Required]
            The update body the contract publishes for this resource.

        Keyword Args

        - ``edit_token`` (str): value for the ``editToken`` header. [optional]
        - ``selector`` (str): ``'profile_id'``, ``'account_id'`` or
          ``'manager_account_id'``; decides which identity header travels.
          Defaults to the scope. [optional]

        Returns
            ApiResponse with the updated resource.
        """
        headers = {'Accept': 'application/json',
                   'Content-Type': 'application/json'}
        edit_token = kwargs.pop('edit_token', None)
        if edit_token:
            headers['editToken'] = edit_token
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path')),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/mediaPlan/v1/marketingGoals/delete', method='POST',
                 headers=['Amazon-Advertising-API-Scope',
                          'Amazon-Ads-AccountId',
                          'Amazon-Advertising-API-Manager-Account'])
    def delete_marketing_goals(self, **kwargs) -> ApiResponse:
        r"""
        Deletes Marketing Goals. It is a ``POST`` to ``/delete``, not an HTTP
        ``DELETE``.

        Request Body [Required]
            The delete body the contract publishes for this resource.

        Keyword Args

        - ``edit_token`` (str): value for the ``editToken`` header. [optional]
        - ``selector`` (str): ``'profile_id'``, ``'account_id'`` or
          ``'manager_account_id'``; decides which identity header travels.
          Defaults to the scope. [optional]

        Returns
            ApiResponse with the outcome.
        """
        headers = {'Accept': 'application/json',
                   'Content-Type': 'application/json'}
        edit_token = kwargs.pop('edit_token', None)
        if edit_token:
            headers['editToken'] = edit_token
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path')),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/mediaPlan/v1/audienceOpportunities/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope',
                          'Amazon-Ads-AccountId',
                          'Amazon-Advertising-API-Manager-Account'])
    def list_audience_opportunities(self, **kwargs) -> ApiResponse:
        r"""
        Lists Audience Opportunities. Read only.

        Request Body
            The list body the contract publishes for this resource.

        Keyword Args

        - ``edit_token`` (str): value for the ``editToken`` header. [optional]
        - ``selector`` (str): ``'profile_id'``, ``'account_id'`` or
          ``'manager_account_id'``; decides which identity header travels.
          Defaults to the scope. [optional]

        Returns
            ApiResponse with the list.
        """
        headers = {'Accept': 'application/json',
                   'Content-Type': 'application/json'}
        edit_token = kwargs.pop('edit_token', None)
        if edit_token:
            headers['editToken'] = edit_token
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path')),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/mediaPlan/v1/audienceOpportunities/{}', method='GET',
                 headers=['Amazon-Advertising-API-Scope',
                          'Amazon-Ads-AccountId',
                          'Amazon-Advertising-API-Manager-Account'])
    def get_audience_opportunity(self, audienceOpportunityId, **kwargs) -> ApiResponse:
        r"""
        Gets one of Audience Opportunities by id. Read only.

        Path Parameters

        - ``audienceOpportunityId`` (str): the id. [required]

        Keyword Args

        - ``edit_token`` (str): value for the ``editToken`` header. [optional]
        - ``selector`` (str): ``'profile_id'``, ``'account_id'`` or
          ``'manager_account_id'``; decides which identity header travels.
          Defaults to the scope. [optional]

        Returns
            ApiResponse with the resource.
        """
        headers = {'Accept': 'application/json'}
        edit_token = kwargs.pop('edit_token', None)
        if edit_token:
            headers['editToken'] = edit_token
        return self._request(fill_query_params(kwargs.pop('path'), audienceOpportunityId),
                             params=kwargs, headers=headers)

    @sp_endpoint('/mediaPlan/v1/audienceOpportunities', method='POST',
                 headers=['Amazon-Advertising-API-Scope',
                          'Amazon-Ads-AccountId',
                          'Amazon-Advertising-API-Manager-Account'])
    def create_audience_opportunity(self, **kwargs) -> ApiResponse:
        r"""
        Creates Audience Opportunities.

        Request Body [Required]
            The create body the contract publishes for this resource.

        Keyword Args

        - ``edit_token`` (str): value for the ``editToken`` header. [optional]
        - ``selector`` (str): ``'profile_id'``, ``'account_id'`` or
          ``'manager_account_id'``; decides which identity header travels.
          Defaults to the scope. [optional]

        Returns
            ApiResponse with the created resource.
        """
        headers = {'Accept': 'application/json',
                   'Content-Type': 'application/json'}
        edit_token = kwargs.pop('edit_token', None)
        if edit_token:
            headers['editToken'] = edit_token
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path')),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/mediaPlan/v1/audienceOpportunities', method='PUT',
                 headers=['Amazon-Advertising-API-Scope',
                          'Amazon-Ads-AccountId',
                          'Amazon-Advertising-API-Manager-Account'])
    def update_audience_opportunity(self, **kwargs) -> ApiResponse:
        r"""
        Updates Audience Opportunities.

        Request Body [Required]
            The update body the contract publishes for this resource.

        Keyword Args

        - ``edit_token`` (str): value for the ``editToken`` header. [optional]
        - ``selector`` (str): ``'profile_id'``, ``'account_id'`` or
          ``'manager_account_id'``; decides which identity header travels.
          Defaults to the scope. [optional]

        Returns
            ApiResponse with the updated resource.
        """
        headers = {'Accept': 'application/json',
                   'Content-Type': 'application/json'}
        edit_token = kwargs.pop('edit_token', None)
        if edit_token:
            headers['editToken'] = edit_token
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path')),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/mediaPlan/v1/audienceOpportunities/delete', method='POST',
                 headers=['Amazon-Advertising-API-Scope',
                          'Amazon-Ads-AccountId',
                          'Amazon-Advertising-API-Manager-Account'])
    def delete_audience_opportunities(self, **kwargs) -> ApiResponse:
        r"""
        Deletes Audience Opportunities. It is a ``POST`` to ``/delete``, not an HTTP
        ``DELETE``.

        Request Body [Required]
            The delete body the contract publishes for this resource.

        Keyword Args

        - ``edit_token`` (str): value for the ``editToken`` header. [optional]
        - ``selector`` (str): ``'profile_id'``, ``'account_id'`` or
          ``'manager_account_id'``; decides which identity header travels.
          Defaults to the scope. [optional]

        Returns
            ApiResponse with the outcome.
        """
        headers = {'Accept': 'application/json',
                   'Content-Type': 'application/json'}
        edit_token = kwargs.pop('edit_token', None)
        if edit_token:
            headers['editToken'] = edit_token
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path')),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/mediaPlan/v1/budgetAllocations/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope',
                          'Amazon-Ads-AccountId',
                          'Amazon-Advertising-API-Manager-Account'])
    def list_budget_allocations(self, **kwargs) -> ApiResponse:
        r"""
        Lists Budget Allocations. Read only.

        Request Body
            The list body the contract publishes for this resource.

        Keyword Args

        - ``edit_token`` (str): value for the ``editToken`` header. [optional]
        - ``selector`` (str): ``'profile_id'``, ``'account_id'`` or
          ``'manager_account_id'``; decides which identity header travels.
          Defaults to the scope. [optional]

        Returns
            ApiResponse with the list.
        """
        headers = {'Accept': 'application/json',
                   'Content-Type': 'application/json'}
        edit_token = kwargs.pop('edit_token', None)
        if edit_token:
            headers['editToken'] = edit_token
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path')),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/mediaPlan/v1/budgetAllocations/{}', method='GET',
                 headers=['Amazon-Advertising-API-Scope',
                          'Amazon-Ads-AccountId',
                          'Amazon-Advertising-API-Manager-Account'])
    def get_budget_allocation(self, budgetAllocationId, **kwargs) -> ApiResponse:
        r"""
        Gets one of Budget Allocations by id. Read only.

        Path Parameters

        - ``budgetAllocationId`` (str): the id. [required]

        Keyword Args

        - ``edit_token`` (str): value for the ``editToken`` header. [optional]
        - ``selector`` (str): ``'profile_id'``, ``'account_id'`` or
          ``'manager_account_id'``; decides which identity header travels.
          Defaults to the scope. [optional]

        Returns
            ApiResponse with the resource.
        """
        headers = {'Accept': 'application/json'}
        edit_token = kwargs.pop('edit_token', None)
        if edit_token:
            headers['editToken'] = edit_token
        return self._request(fill_query_params(kwargs.pop('path'), budgetAllocationId),
                             params=kwargs, headers=headers)

    @sp_endpoint('/mediaPlan/v1/budgetAllocations', method='POST',
                 headers=['Amazon-Advertising-API-Scope',
                          'Amazon-Ads-AccountId',
                          'Amazon-Advertising-API-Manager-Account'])
    def create_budget_allocation(self, **kwargs) -> ApiResponse:
        r"""
        Creates Budget Allocations.

        Request Body [Required]
            The create body the contract publishes for this resource.

        Keyword Args

        - ``edit_token`` (str): value for the ``editToken`` header. [optional]
        - ``selector`` (str): ``'profile_id'``, ``'account_id'`` or
          ``'manager_account_id'``; decides which identity header travels.
          Defaults to the scope. [optional]

        Returns
            ApiResponse with the created resource.
        """
        headers = {'Accept': 'application/json',
                   'Content-Type': 'application/json'}
        edit_token = kwargs.pop('edit_token', None)
        if edit_token:
            headers['editToken'] = edit_token
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path')),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/mediaPlan/v1/budgetAllocations', method='PUT',
                 headers=['Amazon-Advertising-API-Scope',
                          'Amazon-Ads-AccountId',
                          'Amazon-Advertising-API-Manager-Account'])
    def update_budget_allocation(self, **kwargs) -> ApiResponse:
        r"""
        Updates Budget Allocations.

        Request Body [Required]
            The update body the contract publishes for this resource.

        Keyword Args

        - ``edit_token`` (str): value for the ``editToken`` header. [optional]
        - ``selector`` (str): ``'profile_id'``, ``'account_id'`` or
          ``'manager_account_id'``; decides which identity header travels.
          Defaults to the scope. [optional]

        Returns
            ApiResponse with the updated resource.
        """
        headers = {'Accept': 'application/json',
                   'Content-Type': 'application/json'}
        edit_token = kwargs.pop('edit_token', None)
        if edit_token:
            headers['editToken'] = edit_token
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path')),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/mediaPlan/v1/budgetAllocations/delete', method='POST',
                 headers=['Amazon-Advertising-API-Scope',
                          'Amazon-Ads-AccountId',
                          'Amazon-Advertising-API-Manager-Account'])
    def delete_budget_allocations(self, **kwargs) -> ApiResponse:
        r"""
        Deletes Budget Allocations. It is a ``POST`` to ``/delete``, not an HTTP
        ``DELETE``.

        Request Body [Required]
            The delete body the contract publishes for this resource.

        Keyword Args

        - ``edit_token`` (str): value for the ``editToken`` header. [optional]
        - ``selector`` (str): ``'profile_id'``, ``'account_id'`` or
          ``'manager_account_id'``; decides which identity header travels.
          Defaults to the scope. [optional]

        Returns
            ApiResponse with the outcome.
        """
        headers = {'Accept': 'application/json',
                   'Content-Type': 'application/json'}
        edit_token = kwargs.pop('edit_token', None)
        if edit_token:
            headers['editToken'] = edit_token
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path')),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/mediaPlan/v1/audienceSizes/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope',
                          'Amazon-Ads-AccountId',
                          'Amazon-Advertising-API-Manager-Account'])
    def list_audience_sizes(self, **kwargs) -> ApiResponse:
        r"""
        Lists Audience Sizes. Read only.

        Request Body
            The list body the contract publishes for this resource.

        Keyword Args

        - ``edit_token`` (str): value for the ``editToken`` header. [optional]
        - ``selector`` (str): ``'profile_id'``, ``'account_id'`` or
          ``'manager_account_id'``; decides which identity header travels.
          Defaults to the scope. [optional]

        Returns
            ApiResponse with the list.
        """
        headers = {'Accept': 'application/json',
                   'Content-Type': 'application/json'}
        edit_token = kwargs.pop('edit_token', None)
        if edit_token:
            headers['editToken'] = edit_token
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path')),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/mediaPlan/v1/audienceSizes/{}', method='GET',
                 headers=['Amazon-Advertising-API-Scope',
                          'Amazon-Ads-AccountId',
                          'Amazon-Advertising-API-Manager-Account'])
    def get_audience_size(self, audienceSizeId, **kwargs) -> ApiResponse:
        r"""
        Gets one of Audience Sizes by id. Read only.

        Path Parameters

        - ``audienceSizeId`` (str): the id. [required]

        Keyword Args

        - ``edit_token`` (str): value for the ``editToken`` header. [optional]
        - ``selector`` (str): ``'profile_id'``, ``'account_id'`` or
          ``'manager_account_id'``; decides which identity header travels.
          Defaults to the scope. [optional]

        Returns
            ApiResponse with the resource.
        """
        headers = {'Accept': 'application/json'}
        edit_token = kwargs.pop('edit_token', None)
        if edit_token:
            headers['editToken'] = edit_token
        return self._request(fill_query_params(kwargs.pop('path'), audienceSizeId),
                             params=kwargs, headers=headers)

    @sp_endpoint('/mediaPlan/v1/behavioralInsights/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope',
                          'Amazon-Ads-AccountId',
                          'Amazon-Advertising-API-Manager-Account'])
    def list_behavioral_insights(self, **kwargs) -> ApiResponse:
        r"""
        Lists Behavioral Insights. Read only.

        Request Body
            The list body the contract publishes for this resource.

        Keyword Args

        - ``edit_token`` (str): value for the ``editToken`` header. [optional]
        - ``selector`` (str): ``'profile_id'``, ``'account_id'`` or
          ``'manager_account_id'``; decides which identity header travels.
          Defaults to the scope. [optional]

        Returns
            ApiResponse with the list.
        """
        headers = {'Accept': 'application/json',
                   'Content-Type': 'application/json'}
        edit_token = kwargs.pop('edit_token', None)
        if edit_token:
            headers['editToken'] = edit_token
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path')),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/mediaPlan/v1/behavioralInsights/{}', method='GET',
                 headers=['Amazon-Advertising-API-Scope',
                          'Amazon-Ads-AccountId',
                          'Amazon-Advertising-API-Manager-Account'])
    def get_behavioral_insight(self, behavioralInsightId, **kwargs) -> ApiResponse:
        r"""
        Gets one of Behavioral Insights by id. Read only.

        Path Parameters

        - ``behavioralInsightId`` (str): the id. [required]

        Keyword Args

        - ``edit_token`` (str): value for the ``editToken`` header. [optional]
        - ``selector`` (str): ``'profile_id'``, ``'account_id'`` or
          ``'manager_account_id'``; decides which identity header travels.
          Defaults to the scope. [optional]

        Returns
            ApiResponse with the resource.
        """
        headers = {'Accept': 'application/json'}
        edit_token = kwargs.pop('edit_token', None)
        if edit_token:
            headers['editToken'] = edit_token
        return self._request(fill_query_params(kwargs.pop('path'), behavioralInsightId),
                             params=kwargs, headers=headers)

    @sp_endpoint('/mediaPlan/v1/demographicInsights/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope',
                          'Amazon-Ads-AccountId',
                          'Amazon-Advertising-API-Manager-Account'])
    def list_demographic_insights(self, **kwargs) -> ApiResponse:
        r"""
        Lists Demographic Insights. Read only.

        Request Body
            The list body the contract publishes for this resource.

        Keyword Args

        - ``edit_token`` (str): value for the ``editToken`` header. [optional]
        - ``selector`` (str): ``'profile_id'``, ``'account_id'`` or
          ``'manager_account_id'``; decides which identity header travels.
          Defaults to the scope. [optional]

        Returns
            ApiResponse with the list.
        """
        headers = {'Accept': 'application/json',
                   'Content-Type': 'application/json'}
        edit_token = kwargs.pop('edit_token', None)
        if edit_token:
            headers['editToken'] = edit_token
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path')),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/mediaPlan/v1/demographicInsights/{}', method='GET',
                 headers=['Amazon-Advertising-API-Scope',
                          'Amazon-Ads-AccountId',
                          'Amazon-Advertising-API-Manager-Account'])
    def get_demographic_insight(self, demographicInsightId, **kwargs) -> ApiResponse:
        r"""
        Gets one of Demographic Insights by id. Read only.

        Path Parameters

        - ``demographicInsightId`` (str): the id. [required]

        Keyword Args

        - ``edit_token`` (str): value for the ``editToken`` header. [optional]
        - ``selector`` (str): ``'profile_id'``, ``'account_id'`` or
          ``'manager_account_id'``; decides which identity header travels.
          Defaults to the scope. [optional]

        Returns
            ApiResponse with the resource.
        """
        headers = {'Accept': 'application/json'}
        edit_token = kwargs.pop('edit_token', None)
        if edit_token:
            headers['editToken'] = edit_token
        return self._request(fill_query_params(kwargs.pop('path'), demographicInsightId),
                             params=kwargs, headers=headers)

    @sp_endpoint('/mediaPlan/v1/trafficInsights/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope',
                          'Amazon-Ads-AccountId',
                          'Amazon-Advertising-API-Manager-Account'])
    def list_traffic_insights(self, **kwargs) -> ApiResponse:
        r"""
        Lists Traffic Insights. Read only.

        Request Body
            The list body the contract publishes for this resource.

        Keyword Args

        - ``edit_token`` (str): value for the ``editToken`` header. [optional]
        - ``selector`` (str): ``'profile_id'``, ``'account_id'`` or
          ``'manager_account_id'``; decides which identity header travels.
          Defaults to the scope. [optional]

        Returns
            ApiResponse with the list.
        """
        headers = {'Accept': 'application/json',
                   'Content-Type': 'application/json'}
        edit_token = kwargs.pop('edit_token', None)
        if edit_token:
            headers['editToken'] = edit_token
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path')),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/mediaPlan/v1/trafficInsights/{}', method='GET',
                 headers=['Amazon-Advertising-API-Scope',
                          'Amazon-Ads-AccountId',
                          'Amazon-Advertising-API-Manager-Account'])
    def get_traffic_insight(self, trafficInsightId, **kwargs) -> ApiResponse:
        r"""
        Gets one of Traffic Insights by id. Read only.

        Path Parameters

        - ``trafficInsightId`` (str): the id. [required]

        Keyword Args

        - ``edit_token`` (str): value for the ``editToken`` header. [optional]
        - ``selector`` (str): ``'profile_id'``, ``'account_id'`` or
          ``'manager_account_id'``; decides which identity header travels.
          Defaults to the scope. [optional]

        Returns
            ApiResponse with the resource.
        """
        headers = {'Accept': 'application/json'}
        edit_token = kwargs.pop('edit_token', None)
        if edit_token:
            headers['editToken'] = edit_token
        return self._request(fill_query_params(kwargs.pop('path'), trafficInsightId),
                             params=kwargs, headers=headers)

    @sp_endpoint('/mediaPlan/v1/performanceForecasts/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope',
                          'Amazon-Ads-AccountId',
                          'Amazon-Advertising-API-Manager-Account'])
    def list_performance_forecasts(self, **kwargs) -> ApiResponse:
        r"""
        Lists Performance Forecasts. Read only.

        Request Body
            The list body the contract publishes for this resource.

        Keyword Args

        - ``edit_token`` (str): value for the ``editToken`` header. [optional]
        - ``selector`` (str): ``'profile_id'``, ``'account_id'`` or
          ``'manager_account_id'``; decides which identity header travels.
          Defaults to the scope. [optional]

        Returns
            ApiResponse with the list.
        """
        headers = {'Accept': 'application/json',
                   'Content-Type': 'application/json'}
        edit_token = kwargs.pop('edit_token', None)
        if edit_token:
            headers['editToken'] = edit_token
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path')),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/mediaPlan/v1/performanceForecasts/{}', method='GET',
                 headers=['Amazon-Advertising-API-Scope',
                          'Amazon-Ads-AccountId',
                          'Amazon-Advertising-API-Manager-Account'])
    def get_performance_forecast(self, performanceForecastId, **kwargs) -> ApiResponse:
        r"""
        Gets one of Performance Forecasts by id. Read only.

        Path Parameters

        - ``performanceForecastId`` (str): the id. [required]

        Keyword Args

        - ``edit_token`` (str): value for the ``editToken`` header. [optional]
        - ``selector`` (str): ``'profile_id'``, ``'account_id'`` or
          ``'manager_account_id'``; decides which identity header travels.
          Defaults to the scope. [optional]

        Returns
            ApiResponse with the resource.
        """
        headers = {'Accept': 'application/json'}
        edit_token = kwargs.pop('edit_token', None)
        if edit_token:
            headers['editToken'] = edit_token
        return self._request(fill_query_params(kwargs.pop('path'), performanceForecastId),
                             params=kwargs, headers=headers)

    @sp_endpoint('/mediaPlan/v1/exports/mediaPlans', method='POST',
                 headers=['Amazon-Advertising-API-Scope',
                          'Amazon-Ads-AccountId',
                          'Amazon-Advertising-API-Manager-Account'])
    def export_media_plans(self, **kwargs) -> ApiResponse:
        r"""
        Asks for an export of media plans as a file.

        Request Body [Required]
            The export body the contract publishes.

        Keyword Args

        - ``edit_token`` (str): value for the ``editToken`` header. [optional]
        - ``selector`` (str): ``'profile_id'``, ``'account_id'`` or
          ``'manager_account_id'``; decides which identity header travels.
          Defaults to the scope. [optional]

        Returns
            ApiResponse with the export job.
        """
        headers = {'Accept': 'application/json',
                   'Content-Type': 'application/json'}
        edit_token = kwargs.pop('edit_token', None)
        if edit_token:
            headers['editToken'] = edit_token
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path')),
                             data=body, params=kwargs, headers=headers)
