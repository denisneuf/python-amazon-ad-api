"""Frequency group associations /frequencyGroups/v1.

Contract: D16GFMApiFrequencyGroupAssociationV1 3.0, the *Frequency groups
associations* entry at the first level of *Amazon DSP*. Six routes in three
pairs: associate, list the associations, and list the candidates.

The success codes differ per operation and there are four of them: **201** on the
advertiser association, **204** on the campaign association (both with **no
body**), **207** on the two association lists, and **200** on the two candidate
lists.

Plain ``application/json``, and unlike its sibling Frequency groups, here all
three headers are **required**: ``Amazon-Advertising-API-ClientId``,
``Amazon-Advertising-API-Scope`` and ``Amazon-Ads-AccountId``.
"""

from ad_api.base import Client, sp_endpoint, fill_query_params, ApiResponse, Utils


class DspFrequencyAssociations(Client):
    r"""Frequency group associations - /frequencyGroups/v1

    Documentation: https://advertising.amazon.com/API/docs/en-us/dsp-frequency-group-association
    """

    @sp_endpoint('/frequencyGroups/v1/advertiserAssociations', method='PUT',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def associate_advertisers(self, **kwargs) -> ApiResponse:
        r"""
        Associates frequency groups with advertisers.

        Keyword Args

        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
                        ApiResponse, **201**, with **no body**. Do not read the payload.
        """
        headers = {'Accept': 'application/json',
                   'Content-Type': 'application/json'}
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path')),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/frequencyGroups/v1/advertiserAssociations/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def list_advertiser_associations(self, **kwargs) -> ApiResponse:
        r"""
        Lists the advertiser associations. Read only.

        Keyword Args

        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            undefined
        """
        headers = {'Accept': 'application/json',
                   'Content-Type': 'application/json'}
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path')),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/frequencyGroups/v1/advertisers/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def list_advertisers(self, **kwargs) -> ApiResponse:
        r"""
        Lists the advertisers a frequency group can be associated with. Read only.

        Keyword Args

        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            undefined
        """
        headers = {'Accept': 'application/json',
                   'Content-Type': 'application/json'}
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path')),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/frequencyGroups/v1/campaignAssociations', method='PUT',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def associate_campaigns(self, **kwargs) -> ApiResponse:
        r"""
        Associates frequency groups with campaigns.

        Keyword Args

        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
                        ApiResponse, **204**, with **no body**.
        """
        headers = {'Accept': 'application/json',
                   'Content-Type': 'application/json'}
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path')),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/frequencyGroups/v1/campaignAssociations/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def list_campaign_associations(self, **kwargs) -> ApiResponse:
        r"""
        Lists the campaign associations. Read only.

        Keyword Args

        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            undefined
        """
        headers = {'Accept': 'application/json',
                   'Content-Type': 'application/json'}
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path')),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/frequencyGroups/v1/campaigns/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def list_campaigns(self, **kwargs) -> ApiResponse:
        r"""
        Lists the campaigns a frequency group can be associated with. Read only.

        Keyword Args

        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            undefined
        """
        headers = {'Accept': 'application/json',
                   'Content-Type': 'application/json'}
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path')),
                             data=body, params=kwargs, headers=headers)
