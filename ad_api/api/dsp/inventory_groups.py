"""Inventory groups /dsp/inventory.

Contract: Inventory Groups 3.0. Nine operations over eight paths, and **two
generations living side by side**:

- ``/dsp/inventory/packages`` speaks ``vnd.supplypackages``.
- ``/dsp/v1/inventory/inventoryGroups`` speaks plain ``application/json``.

The second family is the newer one and carries the ``v1`` in the path, so no
``version`` argument is needed: the generation is in the URL.

Also ``201`` on the package create, ``204`` on its update, ``201`` on the group
create and ``204`` on the group update.
"""

from ad_api.base import Client, sp_endpoint, fill_query_params, ApiResponse, Utils


class DspInventoryGroups(Client):
    r"""Inventory groups - /dsp/inventory

    Documentation: https://advertising.amazon.com/API/docs/en-us/inventory-groups

    Manages inventory groups and supply packages (two API generations).
    Generation 1 (legacy): ``/dsp/inventory/packages`` with
    ``application/vnd.supplypackages.v{version}+json``. Requires ``Scope`` only.
    Generation 2 (current): ``/dsp/v1/inventory/inventoryGroups`` with plain
    ``application/json``. Requires ``Scope`` and ``AccountId``. ``selector``
    chooses ``profile_id`` | ``account_id``.
    Package create: **201**; Package update: **204** no body.
    Group create: **201**; Group update: **204** no body. Reads: **200**.
    """

    @sp_endpoint('/dsp/inventory/packages', method='POST',
                 headers=['Amazon-Advertising-API-Scope'])
    def create_package(self, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Creates a supply package (legacy generation).

        Request Body [Required]
            Media type: ``application/vnd.supplypackages.v{version}+json``
            | **name** (str): Package name. [required]
            | **inventorySourceIds** (list[str]): Array of inventory source IDs. [required]
            | **description** (str): Package description. [optional]

        Keyword Args

        - ``version`` (str): the version in the media type, ``1``. [optional]

        Returns
            ApiResponse, **201 created**.
            Response schema: ``SupplyPackageCreateResponse``.
            | **supplyPackageId** (str): Created package identifier.
            | **name** (str), **inventorySourceIds** (list[str]), **description** (str).
            | **createdAt** (str), **updatedAt** (str).
        """
        media_type = 'application/vnd.supplypackages.v' + version + '+json'
        headers = {'Accept': media_type}
        headers['Content-Type'] = media_type
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/inventory/packages/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope'])
    def list_packages(self, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Lists supply packages (legacy generation). Read only.

        Request Body [Optional]
            Media type: ``application/vnd.supplypackages.v{version}+json``
            | **filters** (object): Filter criteria. [optional]
            |   **supplyPackageIdFilter** (object): Filter by package IDs.
            |     **supplyPackageIds** (list[str]): Array of package IDs.
            | **pagination** (object): Pagination settings.
            |   **pageSize** (int): Page size [1,1000], default 100.
            |   **nextToken** (str): Pagination token from previous response.

        Keyword Args

        - ``version`` (str): the version in the media type, ``1``. [optional]

        Returns
            ApiResponse, ``200``, with the packages.
            Response schema: ``SupplyPackagesListResponse``.
            | **packages** (list): Array of package objects.
            |   Each: **supplyPackageId** (str), **name** (str),
            |     **inventorySourceIds** (list[str]), **description** (str),
            |     **createdAt** (str), **updatedAt** (str).
            | **nextToken** (str): Pagination token for next page.
            | **totalResults** (int): Total matching results.
        """
        media_type = 'application/vnd.supplypackages.v' + version + '+json'
        headers = {'Accept': media_type}
        headers['Content-Type'] = media_type
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/inventory/packages/{}', method='PUT',
                 headers=['Amazon-Advertising-API-Scope'])
    def update_package(self, supplyPackageId, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Updates a supply package (legacy generation).

        Path Parameters
            | **supplyPackageId** (str): The package identifier. [required]

        Request Body [Required]
            Media type: ``application/vnd.supplypackages.v{version}+json``
            | **name** (str): Package name. [optional]
            | **inventorySourceIds** (list[str]): Array of inventory source IDs. [optional]
            | **description** (str): Package description. [optional]

        Keyword Args

        - ``version`` (str): the version in the media type, ``1``. [optional]

        Returns
            ApiResponse, **204**, with **no body**.
        """
        media_type = 'application/vnd.supplypackages.v' + version + '+json'
        headers = {'Accept': media_type}
        headers['Content-Type'] = media_type
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path'), supplyPackageId),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/inventorySourceInventoryGroups/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def list_inventory_source_groups(self, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Lists the inventory groups of the inventory sources. Read only.

        The request speaks ``vnd.inventorydiscoveryinventorygroups`` and **the answer
        speaks ``vnd.supplypackages``**: two names.

        Request Body [Optional]
            Media type: ``application/vnd.inventorydiscoveryinventorygroups.v{version}+json``
            | **filters** (object): Filter criteria. [optional]
            |   **inventorySourceIdFilter** (object): Filter by inventory source IDs.
            |     **inventorySourceIds** (list[str]): Array of inventory source IDs.
            | **pagination** (object): Pagination settings.
            |   **pageSize** (int): Page size [1,1000], default 100.
            |   **nextToken** (str): Pagination token from previous response.

        Keyword Args

        - ``version`` (str): the version in the media type, ``1``. [optional]
        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, ``200``, with the groups. The answer is ``supplypackages``.
            Response schema: ``InventorySourceGroupsListResponse`` (media type:
            ``application/vnd.supplypackages.v{version}+json``).
            | **groups** (list): Array of group objects.
            |   Each: **inventorySourceId** (str), **groupId** (str), **name** (str).
            | **nextToken** (str): Pagination token for next page.
            | **totalResults** (int): Total matching results.
        """
        media_type = 'application/vnd.inventorydiscoveryinventorygroups.v' + version + '+json'
        headers = {'Accept': media_type}
        headers['Content-Type'] = media_type
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/v1/inventory/eligibility/inventoryGroups/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def list_eligible_inventory_groups(self, **kwargs) -> ApiResponse:
        r"""
        Lists the inventory groups an advertiser is eligible for. Read only.

        Plain ``application/json``; no ``vnd`` here.

        Request Body [Optional]
            Media type: ``application/json``
            | **filters** (object): Filter criteria. [optional]
            |   **inventoryGroupIdFilter** (object): Filter by inventory group IDs.
            |     **inventoryGroupIds** (list[str]): Array of inventory group IDs.
            | **pagination** (object): Pagination settings.
            |   **pageSize** (int): Page size [1,1000], default 100.
            |   **nextToken** (str): Pagination token from previous response.

        Keyword Args

        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, ``200``, with the eligibility.
            Response schema: ``EligibleInventoryGroupsListResponse``.
            | **inventoryGroups** (list): Array of eligible inventory group objects.
            |   Each: **inventoryGroupId** (str), **name** (str), **description** (str),
            |     **inventorySourceIds** (list[str]), **status** (str).
            | **nextToken** (str): Pagination token for next page.
            | **totalResults** (int): Total matching results.
        """
        headers = {'Accept': 'application/json'}
        headers['Content-Type'] = 'application/json'
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/v1/inventory/inventoryGroups', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def create_inventory_group(self, **kwargs) -> ApiResponse:
        r"""
        Creates an inventory group (current generation).

        Request Body [Required]
            Media type: ``application/json``
            | **name** (str): Inventory group name. [required]
            | **description** (str): Group description. [optional]
            | **inventorySourceIds** (list[str]): Array of inventory source IDs. [required]

        Keyword Args

        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, **201 created**.
            Response schema: ``InventoryGroupCreateResponse``.
            | **inventoryGroupId** (str): Created group identifier.
            | **name** (str), **description** (str), **inventorySourceIds** (list[str]),
            | **status** (str): ``ACTIVE``, **createdAt** (str), **updatedAt** (str).
        """
        headers = {'Accept': 'application/json'}
        headers['Content-Type'] = 'application/json'
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/v1/inventory/inventoryGroups', method='PUT',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def update_inventory_group(self, **kwargs) -> ApiResponse:
        r"""
        Updates an inventory group. The id goes in the body, not in the path.

        Request Body [Required]
            Media type: ``application/json``
            | **inventoryGroupId** (str): Group identifier. [required]
            | **name** (str): Inventory group name. [optional]
            | **description** (str): Group description. [optional]
            | **inventorySourceIds** (list[str]): Array of inventory source IDs. [optional]

        Keyword Args

        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, **204**, with **no body**.
        """
        headers = {'Accept': 'application/json'}
        headers['Content-Type'] = 'application/json'
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/v1/inventory/inventoryGroups/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def list_inventory_groups(self, **kwargs) -> ApiResponse:
        r"""
        Lists inventory groups (current generation). Read only.

        Request Body [Optional]
            Media type: ``application/json``
            | **filters** (object): Filter criteria. [optional]
            |   **inventoryGroupIdFilter** (object): Filter by inventory group IDs.
            |     **inventoryGroupIds** (list[str]): Array of inventory group IDs.
            |   **nameFilter** (object): Filter by name pattern.
            |     **name** (str): Name substring to match.
            | **sort** (object): Sort configuration.
            |   **field** (str): Sort field (``name``, ``createdAt``, ``updatedAt``).
            |   **order** (str): Sort order (``ASC``, ``DESC``).
            | **pagination** (object): Pagination settings.
            |   **pageSize** (int): Page size [1,1000], default 100.
            |   **nextToken** (str): Pagination token from previous response.

        Keyword Args

        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, ``200``, with the groups.
            Response schema: ``InventoryGroupsListResponse``.
            | **inventoryGroups** (list): Array of inventory group objects.
            |   Each: **inventoryGroupId** (str), **name** (str), **description** (str),
            |     **inventorySourceIds** (list[str]), **status** (str),
            |     **createdAt** (str), **updatedAt** (str).
            | **nextToken** (str): Pagination token for next page.
            | **totalResults** (int): Total matching results.
        """
        headers = {'Accept': 'application/json'}
        headers['Content-Type'] = 'application/json'
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/v1/inventory/inventoryGroups/{}/adgroups/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def list_inventory_group_ad_groups(self, inventoryGroupId, **kwargs) -> ApiResponse:
        r"""
        Lists the ad groups of an inventory group. Read only.

        Path Parameters
            | **inventoryGroupId** (str): The group identifier. [required]

        Request Body [Optional]
            Media type: ``application/json``
            | **filters** (object): Filter criteria. [optional]
            |   **adGroupIdFilter** (object): Filter by ad group IDs.
            |     **adGroupIds** (list[str]): Array of ad group IDs.
            | **pagination** (object): Pagination settings.
            |   **pageSize** (int): Page size [1,1000], default 100.
            |   **nextToken** (str): Pagination token from previous response.

        Keyword Args

        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, ``200``, with the ad groups.
            Response schema: ``InventoryGroupAdGroupsListResponse``.
            | **adGroups** (list): Array of ad group objects.
            |   Each: **adGroupId** (str), **name** (str), **campaignId** (str),
            |     **state** (str), **createdAt** (str), **updatedAt** (str).
            | **nextToken** (str): Pagination token for next page.
            | **totalResults** (int): Total matching results.
        """
        headers = {'Accept': 'application/json'}
        headers['Content-Type'] = 'application/json'
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path'), inventoryGroupId),
                             data=body, params=kwargs, headers=headers)