"""Ad Group and Campaign /dsp/v1.

Contract: Ad Group and Campaign - V1 3.0, the first child of *Campaign
management* in the vendor tree. Six operations over four paths: the two PATCH
share their path with the two POST, which is why the tree counts four.

Plain ``application/json`` throughout: no ``vnd`` type and no version to build.

Headers: ``Amazon-Advertising-API-ClientId`` and ``Amazon-Ads-AccountId`` are
required, ``Amazon-Advertising-API-Scope`` is optional and ``selector`` decides
between the last two.

**207 is the normal answer** on the four writes, one result per entity. The two
``list`` routes answer 200, because a read either succeeds or does not.
"""

from ad_api.base import Client, sp_endpoint, fill_query_params, ApiResponse, Utils


class DspAdGroupAndCampaign(Client):
    r"""Ad Group and Campaign - /dsp/v1

    Documentation: https://advertising.amazon.com/API/docs/en-us/dsp-ad-group-and-campaign
    """

    @sp_endpoint('/dsp/v1/campaigns', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def create_campaigns(self, **kwargs) -> ApiResponse:
        r"""
        Creates campaigns. The body carries a list, which is why the answer is 207:
                one result per campaign, and one failure does not sink the rest.

        Keyword Args

        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, **207** multi-status, one per campaign.
        """
        headers = {'Accept': 'application/json',
                   'Content-Type': 'application/json'}
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/v1/campaigns', method='PATCH',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def update_campaigns(self, **kwargs) -> ApiResponse:
        r"""
        Updates campaigns in bulk. Same path as the create; the verb is the difference.

        Keyword Args

        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, **207** multi-status.
        """
        headers = {'Accept': 'application/json',
                   'Content-Type': 'application/json'}
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/v1/campaigns/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def list_campaigns(self, **kwargs) -> ApiResponse:
        r"""
        Lists campaigns. Read only, `POST` because the filters go in the body.

        Keyword Args

        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, ``200``, with the list and its pagination.
        """
        headers = {'Accept': 'application/json',
                   'Content-Type': 'application/json'}
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/v1/adGroups', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def create_ad_groups(self, **kwargs) -> ApiResponse:
        r"""
        Creates ad groups.

        Keyword Args

        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, **207** multi-status, one per ad group.
        """
        headers = {'Accept': 'application/json',
                   'Content-Type': 'application/json'}
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/v1/adGroups', method='PATCH',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def update_ad_groups(self, **kwargs) -> ApiResponse:
        r"""
        Updates ad groups in bulk.

        Keyword Args

        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, **207** multi-status.
        """
        headers = {'Accept': 'application/json',
                   'Content-Type': 'application/json'}
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/v1/adGroups/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def list_ad_groups(self, **kwargs) -> ApiResponse:
        r"""
        Lists ad groups. Read only.

        Keyword Args

        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, ``200``, with the list and its pagination.
        """
        headers = {'Accept': 'application/json',
                   'Content-Type': 'application/json'}
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)
