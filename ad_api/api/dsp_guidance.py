"""Guidance /dsp/v1/guidance.

Contract: DSP Guidance 3.0, the *Guidance* entry at the first level of
*Amazon DSP*. Three read routes, one per scope: ad groups, advertisers and
campaigns.

Each route has its own request media type naming the scope, and all three share
one response type. The version appears twice in the name, as V1 and as .v1.0,
and both come from the one ``version`` argument.

Headers: Amazon-Advertising-API-ClientId and Amazon-Ads-AccountId are required,
and Amazon-Advertising-API-Scope and Accept-Language are optional. The language
goes through accept_language=.
"""

from ad_api.base import Client, sp_endpoint, fill_query_params, ApiResponse, Utils


class DspGuidance(Client):
    r"""Guidance - /dsp/v1/guidance

    Documentation: https://advertising.amazon.com/API/docs/en-us/dsp-guidance
    """

    @sp_endpoint("/dsp/v1/guidance/adGroups/list", method="POST",
                 headers=["Amazon-Advertising-API-Scope",
                          "Amazon-Ads-AccountId"])
    def list_ad_group_guidance(self, version: str = "1.0", **kwargs) -> ApiResponse:
        r"""
        Lists the guidance for ad groups. Read only, POST because the filter goes
        in the body.

        Keyword Args

        - ``version`` (str): the version, ``1.0``. It appears twice in the
          media type, as ``V1`` and as ``.v1.0``. [optional]
        - ``accept_language`` (str): the ``Accept-Language`` header. [optional]
        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, ``200``.
        """
        media_type = ("application/vnd.dspRecommendationsListAdGroupGuidanceV"
                      + version.split(".")[0] + "Request.v" + version + "+json")
        accept = ("application/vnd.dspRecommendationsListGuidanceV"
                  + version.split(".")[0] + "Response.v" + version + "+json")
        headers = {"Accept": accept, "Content-Type": media_type}
        language = kwargs.pop("accept_language", None)
        if language:
            headers["Accept-Language"] = language
        body = Utils.convert_body(kwargs.pop("body"), False)
        return self._request(fill_query_params(kwargs.pop("path")),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint("/dsp/v1/guidance/advertisers/list", method="POST",
                 headers=["Amazon-Advertising-API-Scope",
                          "Amazon-Ads-AccountId"])
    def list_advertiser_guidance(self, version: str = "1.0", **kwargs) -> ApiResponse:
        r"""
        Lists the guidance for advertisers. Read only.

        Keyword Args

        - ``version`` (str): the version, ``1.0``. It appears twice in the
          media type, as ``V1`` and as ``.v1.0``. [optional]
        - ``accept_language`` (str): the ``Accept-Language`` header. [optional]
        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, ``200``.
        """
        media_type = ("application/vnd.dspRecommendationsListAdvertiserGuidanceV"
                      + version.split(".")[0] + "Request.v" + version + "+json")
        accept = ("application/vnd.dspRecommendationsListGuidanceV"
                  + version.split(".")[0] + "Response.v" + version + "+json")
        headers = {"Accept": accept, "Content-Type": media_type}
        language = kwargs.pop("accept_language", None)
        if language:
            headers["Accept-Language"] = language
        body = Utils.convert_body(kwargs.pop("body"), False)
        return self._request(fill_query_params(kwargs.pop("path")),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint("/dsp/v1/guidance/campaigns/list", method="POST",
                 headers=["Amazon-Advertising-API-Scope",
                          "Amazon-Ads-AccountId"])
    def list_campaign_guidance(self, version: str = "1.0", **kwargs) -> ApiResponse:
        r"""
        Lists the guidance for campaigns. Read only.

        Keyword Args

        - ``version`` (str): the version, ``1.0``. It appears twice in the
          media type, as ``V1`` and as ``.v1.0``. [optional]
        - ``accept_language`` (str): the ``Accept-Language`` header. [optional]
        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, ``200``.
        """
        media_type = ("application/vnd.dspRecommendationsListCampaignGuidanceV"
                      + version.split(".")[0] + "Request.v" + version + "+json")
        accept = ("application/vnd.dspRecommendationsListGuidanceV"
                  + version.split(".")[0] + "Response.v" + version + "+json")
        headers = {"Accept": accept, "Content-Type": media_type}
        language = kwargs.pop("accept_language", None)
        if language:
            headers["Accept-Language"] = language
        body = Utils.convert_body(kwargs.pop("body"), False)
        return self._request(fill_query_params(kwargs.pop("path")),
                             data=body, params=kwargs, headers=headers)
