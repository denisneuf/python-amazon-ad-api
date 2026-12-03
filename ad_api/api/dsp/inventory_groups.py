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
    """

    @sp_endpoint('/dsp/inventory/packages', method='POST',
                 headers=['Amazon-Advertising-API-Scope'])
    def create_package(self, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Creates a supply package.

        Keyword Args

        - ``version`` (str): the version in the media type, ``1``. [optional]

        Returns
            ApiResponse, **201 created**.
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
        Lists supply packages. Read only.

        Keyword Args

        - ``version`` (str): the version in the media type, ``1``. [optional]

        Returns
            ApiResponse, ``200``, with the packages.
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
        Updates a supply package.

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

        Keyword Args

        - ``version`` (str): the version in the media type, ``1``. [optional]

        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, ``200``, with the groups. The answer is ``supplypackages``.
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

        Keyword Args

        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, ``200``, with the eligibility.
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
        Creates an inventory group.

        Keyword Args

        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, **201 created**.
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
        Lists inventory groups. Read only.

        Keyword Args

        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, ``200``, with the groups.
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

        - ``inventoryGroupId`` (str): the group. [required]

        Keyword Args

        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, ``200``, with the ad groups.
        """
        headers = {'Accept': 'application/json'}
        headers['Content-Type'] = 'application/json'
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path'), inventoryGroupId),
                             data=body, params=kwargs, headers=headers)
