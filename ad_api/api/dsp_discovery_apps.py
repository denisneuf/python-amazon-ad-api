"""Discovery - Apps /dsp/v1/apps/list.

Contract: Discovery - Apps - V1 3.0. One read route, plain ``application/json``.

``ClientId`` is the only required header here; ``Scope`` and
``Amazon-Ads-AccountId`` are both optional in the contract.

"""

from ad_api.base import Client, sp_endpoint, fill_query_params, ApiResponse, Utils


class DspDiscoveryApps(Client):
    r"""Discovery - Apps - /dsp/v1/apps

    Documentation: https://advertising.amazon.com/API/docs/en-us/dsp-discovery-apps
    """

    @sp_endpoint('/dsp/v1/apps/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def list_apps(self, **kwargs) -> ApiResponse:
        r"""
        Lists the apps a campaign can target. Read only.

        Keyword Args

        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, ``200``, with the apps.
        """
        headers = {'Accept': 'application/json'}
        headers['Content-Type'] = 'application/json'
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)
