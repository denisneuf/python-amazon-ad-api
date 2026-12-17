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

        **version** (str): Media type version (default: "1") [optional]

        **selector** (str): ``profile_id`` or ``account_id`` [optional]

        Request Body [Required]
            Media type: ``application/vnd.supplypackages.v{version}+json``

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
                 - Package name.
               * - **inventorySourceIds**
                 - list[str]
                 - **Yes**
                 - Array of inventory source IDs.
               * - **description**
                 - str
                 - No
                 - Package description.

        Returns
            ApiResponse: ``201`` Created. Response media type: ``application/vnd.supplypackages.v{version}+json``.

            .. list-table::
               :header-rows: 1
               :widths: 20 20 60

               * - Field
                 - Type
                 - Description
               * - **supplyPackageId**
                 - str
                 - Created package identifier.
               * - **name**
                 - str
                 - Package name.
               * - **inventorySourceIds**
                 - list[str]
                 - Array of inventory source IDs.
               * - **description**
                 - str
                 - Package description.
               * - **createdAt**
                 - str
                 - ISO 8601 timestamp.
               * - **updatedAt**
                 - str
                 - ISO 8601 timestamp.

        Error responses: ``400``, ``401``, ``403``, ``429``, ``500`` as application/json Error object.
        """
        media_type = 'application/vnd.supplypackages.v' + version + '+json'
        headers = {
            'Accept': media_type,
            'Content-Type': media_type
        }
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/inventory/packages/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope'])
    def list_packages(self, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Lists supply packages (legacy generation). Read only.

        **version** (str): Media type version (default: "1") [optional]

        **selector** (str): ``profile_id`` or ``account_id`` [optional]

        Request Body [Optional]
            Media type: ``application/vnd.supplypackages.v{version}+json``

            .. list-table::
               :header-rows: 1
               :widths: 20 20 10 50

               * - Field
                 - Type
                 - Required
                 - Description
               * - **filters** (dict)
                 - object
                 - No
                 - Filter criteria.
                   - **supplyPackageIdFilter** (dict): Filter by package IDs.
                     - **supplyPackageIds** (list[str]): Array of package IDs.
               * - **pagination** (dict)
                 - object
                 - No
                 - Pagination settings.
                   - **pageSize** (int): Page size [1,1000], default 100.
                   - **nextToken** (str): Pagination token from previous response.

        Returns
            ApiResponse: ``200``. Response media type: ``application/vnd.supplypackages.v{version}+json``.

            .. list-table::
               :header-rows: 1
               :widths: 20 20 60

               * - Field
                 - Type
                 - Description
               * - **packages**
                 - list
                 - Array of package objects.
               * - **nextToken**
                 - str
                 - Pagination token for next page.
               * - **totalResults**
                 - int
                 - Total matching results.

            **Package** object:
            .. list-table::
               :header-rows: 1
               :widths: 20 20 60

               * - Field
                 - Type
                 - Description
               * - **supplyPackageId**
                 - str
                 - Package identifier.
               * - **name**
                 - str
                 - Package name.
               * - **inventorySourceIds**
                 - list[str]
                 - Array of inventory source IDs.
               * - **description**
                 - str
                 - Package description.
               * - **createdAt**
                 - str
                 - ISO 8601 timestamp.
               * - **updatedAt**
                 - str
                 - ISO 8601 timestamp.

        Error responses: ``400``, ``401``, ``403``, ``429``, ``500`` as application/json Error object.
        """
        media_type = 'application/vnd.supplypackages.v' + version + '+json'
        headers = {
            'Accept': media_type,
            'Content-Type': media_type
        }
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/inventory/packages/{}', method='PUT',
                 headers=['Amazon-Advertising-API-Scope'])
    def update_package(self, supplyPackageId, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Updates a supply package (legacy generation).

        **supplyPackageId** (str): The package identifier (path parameter, required)

        **version** (str): Media type version (default: "1") [optional]

        **selector** (str): ``profile_id`` or ``account_id`` [optional]

        Request Body [Required]
            Media type: ``application/vnd.supplypackages.v{version}+json``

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
                 - Package name.
               * - **inventorySourceIds**
                 - list[str]
                 - No
                 - Array of inventory source IDs.
               * - **description**
                 - str
                 - No
                 - Package description.

        Returns
            ApiResponse: ``204`` No Content. No response body.

        Error responses: ``400``, ``401``, ``403``, ``429``, ``500`` as application/json Error object.
        """
        media_type = 'application/vnd.supplypackages.v' + version + '+json'
        headers = {
            'Accept': media_type,
            'Content-Type': media_type
        }
        path = fill_query_params(kwargs.pop('path'), supplyPackageId)
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(path, data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/inventorySourceInventoryGroups/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def list_inventory_source_groups(self, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Lists the inventory groups of the inventory sources. Read only.

        The request speaks ``vnd.inventorydiscoveryinventorygroups`` and **the answer
        speaks ``vnd.supplypackages``**: two names.

        **version** (str): Media type version (default: "1") [optional]

        **selector** (str): ``profile_id`` or ``account_id`` [optional]

        Request Body [Optional]
            Media type: ``application/vnd.inventorydiscoveryinventorygroups.v{version}+json``

            .. list-table::
               :header-rows: 1
               :widths: 20 20 10 50

               * - Field
                 - Type
                 - Required
                 - Description
               * - **filters** (dict)
                 - object
                 - No
                 - Filter criteria.
                   - **inventorySourceIdFilter** (dict): Filter by inventory source IDs.
                     - **inventorySourceIds** (list[str]): Array of inventory source IDs.
               * - **pagination** (dict)
                 - object
                 - No
                 - Pagination settings.
                   - **pageSize** (int): Page size [1,1000], default 100.
                   - **nextToken** (str): Pagination token from previous response.

        Returns
            ApiResponse: ``200``. Response media type: ``application/vnd.supplypackages.v{version}+json``.

            .. list-table::
               :header-rows: 1
               :widths: 20 20 60

               * - Field
                 - Type
                 - Description
               * - **groups**
                 - list
                 - Array of group objects.
               * - **nextToken**
                 - str
                 - Pagination token for next page.
               * - **totalResults**
                 - int
                 - Total matching results.

            **Group** object:
            .. list-table::
               :header-rows: 1
               :widths: 20 20 60

               * - Field
                 - Type
                 - Description
               * - **inventorySourceId**
                 - str
                 - Inventory source identifier.
               * - **groupId**
                 - str
                 - Group identifier.
               * - **name**
                 - str
                 - Group name.

        Error responses: ``400``, ``401``, ``403``, ``429``, ``500`` as application/json Error object.
        """
        media_type = 'application/vnd.inventorydiscoveryinventorygroups.v' + version + '+json'
        headers = {
            'Accept': media_type,
            'Content-Type': media_type
        }
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/v1/inventory/eligibility/inventoryGroups/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def list_eligible_inventory_groups(self, **kwargs) -> ApiResponse:
        r"""
        Lists the inventory groups an advertiser is eligible for. Read only.

        Plain ``application/json``; no ``vnd`` here.

        **selector** (str): ``profile_id`` or ``account_id`` [optional]

        Request Body [Optional]
            Media type: ``application/json``

            .. list-table::
               :header-rows: 1
               :widths: 20 20 10 50

               * - Field
                 - Type
                 - Required
                 - Description
               * - **filters** (dict)
                 - object
                 - No
                 - Filter criteria.
                   - **inventoryGroupIdFilter** (dict): Filter by inventory group IDs.
                     - **inventoryGroupIds** (list[str]): Array of inventory group IDs.
               * - **pagination** (dict)
                 - object
                 - No
                 - Pagination settings.
                   - **pageSize** (int): Page size [1,1000], default 100.
                   - **nextToken** (str): Pagination token from previous response.

        Returns
            ApiResponse: ``200``. Response media type: ``application/json``.

            .. list-table::
               :header-rows: 1
               :widths: 20 20 60

               * - Field
                 - Type
                 - Description
               * - **inventoryGroups**
                 - list
                 - Array of eligible inventory group objects.
               * - **nextToken**
                 - str
                 - Pagination token for next page.
               * - **totalResults**
                 - int
                 - Total matching results.

            **Eligible Inventory Group** object:
            .. list-table::
               :header-rows: 1
               :widths: 20 20 60

               * - Field
                 - Type
                 - Description
               * - **inventoryGroupId**
                 - str
                 - Inventory group identifier.
               * - **name**
                 - str
                 - Group name.
               * - **description**
                 - str
                 - Group description.
               * - **inventorySourceIds**
                 - list[str]
                 - Array of inventory source IDs.
               * - **status**
                 - str
                 - Group status.

        Error responses: ``400``, ``401``, ``403``, ``429``, ``500`` as application/json Error object.
        """
        headers = {
            'Accept': 'application/json',
            'Content-Type': 'application/json'
        }
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/v1/inventory/inventoryGroups', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def create_inventory_group(self, **kwargs) -> ApiResponse:
        r"""
        Creates an inventory group (current generation).

        **selector** (str): ``profile_id`` or ``account_id`` [optional]

        Request Body [Required]
            Media type: ``application/json``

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
                 - Inventory group name.
               * - **description**
                 - str
                 - No
                 - Group description.
               * - **inventorySourceIds**
                 - list[str]
                 - **Yes**
                 - Array of inventory source IDs.

        Returns
            ApiResponse: ``201`` Created. Response media type: ``application/json``.

            .. list-table::
               :header-rows: 1
               :widths: 20 20 60

               * - Field
                 - Type
                 - Description
               * - **inventoryGroupId**
                 - str
                 - Created group identifier.
               * - **name**
                 - str
                 - Group name.
               * - **description**
                 - str
                 - Group description.
               * - **inventorySourceIds**
                 - list[str]
                 - Array of inventory source IDs.
               * - **status**
                 - str
                 - Group status (e.g., "ACTIVE").
               * - **createdAt**
                 - str
                 - ISO 8601 timestamp.
               * - **updatedAt**
                 - str
                 - ISO 8601 timestamp.

        Error responses: ``400``, ``401``, ``403``, ``429``, ``500`` as application/json Error object.
        """
        headers = {
            'Accept': 'application/json',
            'Content-Type': 'application/json'
        }
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/v1/inventory/inventoryGroups', method='PUT',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def update_inventory_group(self, **kwargs) -> ApiResponse:
        r"""
        Updates an inventory group. The id goes in the body, not in the path.

        **selector** (str): ``profile_id`` or ``account_id`` [optional]

        Request Body [Required]
            Media type: ``application/json``

            .. list-table::
               :header-rows: 1
               :widths: 20 20 10 50

               * - Field
                 - Type
                 - Required
                 - Description
               * - **inventoryGroupId**
                 - str
                 - **Yes**
                 - Group identifier.
               * - **name**
                 - str
                 - No
                 - Inventory group name.
               * - **description**
                 - str
                 - No
                 - Group description.
               * - **inventorySourceIds**
                 - list[str]
                 - No
                 - Array of inventory source IDs.

        Returns
            ApiResponse: ``204`` No Content. No response body.

        Error responses: ``400``, ``401``, ``403``, ``429``, ``500`` as application/json Error object.
        """
        headers = {
            'Accept': 'application/json',
            'Content-Type': 'application/json'
        }
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/v1/inventory/inventoryGroups/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def list_inventory_groups(self, **kwargs) -> ApiResponse:
        r"""
        Lists inventory groups (current generation). Read only.

        **selector** (str): ``profile_id`` or ``account_id`` [optional]

        Request Body [Optional]
            Media type: ``application/json``

            .. list-table::
               :header-rows: 1
               :widths: 20 20 10 50

               * - Field
                 - Type
                 - Required
                 - Description
               * - **filters** (dict)
                 - object
                 - No
                 - Filter criteria. Contains optional sub-fields:
                   inventoryGroupIdFilter (with inventoryGroupIds list[str]),
                   nameFilter (with name str).
               * - **sort** (dict)
                 - object
                 - No
                 - Sort configuration. Contains optional sub-fields:
                   field (str: name, createdAt, updatedAt),
                   order (str: ASC, DESC).
               * - **pagination** (dict)
                 - object
                 - No
                 - Pagination settings. Contains optional sub-fields:
                   pageSize (int: 1-1000, default 100),
                   nextToken (str).

        Returns
            ApiResponse: ``200``. Response media type: ``application/json``.

            .. list-table::
               :header-rows: 1
               :widths: 20 20 60

               * - Field
                 - Type
                 - Description
               * - **inventoryGroups**
                 - list
                 - Array of inventory group objects.
               * - **nextToken**
                 - str
                 - Pagination token for next page.
               * - **totalResults**
                 - int
                 - Total matching results.

            **Inventory Group** object:
            .. list-table::
               :header-rows: 1
               :widths: 20 20 60

               * - Field
                 - Type
                 - Description
               * - **inventoryGroupId**
                 - str
                 - Inventory group identifier.
               * - **name**
                 - str
                 - Group name.
               * - **description**
                 - str
                 - Group description.
               * - **inventorySourceIds**
                 - list[str]
                 - Array of inventory source IDs.
               * - **status**
                 - str
                 - Group status.
               * - **createdAt**
                 - str
                 - ISO 8601 timestamp.
               * - **updatedAt**
                 - str
                 - ISO 8601 timestamp.

        Error responses: ``400``, ``401``, ``403``, ``429``, ``500`` as application/json Error object.
        """
        headers = {
            'Accept': 'application/json',
            'Content-Type': 'application/json'
        }
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/v1/inventory/inventoryGroups/{}/adgroups/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def list_inventory_group_ad_groups(self, inventoryGroupId, **kwargs) -> ApiResponse:
        r"""
        Lists the ad groups of an inventory group. Read only.

        **inventoryGroupId** (str): The group identifier (path parameter, required)

        **selector** (str): ``profile_id`` or ``account_id`` [optional]

        Request Body [Optional]
            Media type: ``application/json``

            .. list-table::
               :header-rows: 1
               :widths: 20 20 10 50

               * - Field
                 - Type
                 - Required
                 - Description
               * - **filters** (dict)
                 - object
                 - No
                 - Filter criteria.
                   - **adGroupIdFilter** (dict): Filter by ad group IDs.
                     - **adGroupIds** (list[str]): Array of ad group IDs.
               * - **pagination** (dict)
                 - object
                 - No
                 - Pagination settings.
                   - **pageSize** (int): Page size [1,1000], default 100.
                   - **nextToken** (str): Pagination token from previous response.

        Returns
            ApiResponse: ``200``. Response media type: ``application/json``.

            .. list-table::
               :header-rows: 1
               :widths: 20 20 60

               * - Field
                 - Type
                 - Description
               * - **adGroups**
                 - list
                 - Array of ad group objects.
               * - **nextToken**
                 - str
                 - Pagination token for next page.
               * - **totalResults**
                 - int
                 - Total matching results.

            **Ad Group** object:
            .. list-table::
               :header-rows: 1
               :widths: 20 20 60

               * - Field
                 - Type
                 - Description
               * - **adGroupId**
                 - str
                 - Ad group identifier.
               * - **name**
                 - str
                 - Ad group name.
               * - **campaignId**
                 - str
                 - Campaign identifier.
               * - **state**
                 - str
                 - Ad group state.
               * - **createdAt**
                 - str
                 - ISO 8601 timestamp.
               * - **updatedAt**
                 - str
                 - ISO 8601 timestamp.

        Error responses: ``400``, ``401``, ``403``, ``429``, ``500`` as application/json Error object.
        """
        headers = {
            'Accept': 'application/json',
            'Content-Type': 'application/json'
        }
        path = fill_query_params(kwargs.pop('path'), inventoryGroupId)
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(path, data=body, params=kwargs, headers=headers)