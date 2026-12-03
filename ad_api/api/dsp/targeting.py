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
    """

    @sp_endpoint('/dsp/v1/targets', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def create_targets(self, **kwargs) -> ApiResponse:
        r"""
        Creates targets on an ad group.

        Keyword Args

        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, **207** multi-status, one per target.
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

        Keyword Args

        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, **207** multi-status.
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

        Keyword Args

        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, **207** multi-status.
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

        Keyword Args

        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, ``200``, with the targets.
        """
        headers = {'Accept': 'application/json'}
        headers['Content-Type'] = 'application/json'
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)
