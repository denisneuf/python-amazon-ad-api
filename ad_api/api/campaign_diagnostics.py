"""Campaign diagnostics /diagnostics/campaigns/issues.

Contract: Diagnostics 3.0. One route, ``POST``, media type
``application/vnd.campaigndiagnosticsissues.v1+json`` for both the body and the
answer. It identifies the caller with ``Amazon-Advertising-API-Scope``.

The contract marks the family as deprecated: retired on 1 December 2025, and no
new callers accepted since 20 June 2025. A live call answers ``401`` with
``The Campaign Diagnostics API has been deprecated and new callers are not
allowed to onboard``, which is onboarding being closed, not a broken request.
"""

from ad_api.base import Client, sp_endpoint, fill_query_params, ApiResponse, Utils


class CampaignDiagnostics(Client):
    r"""Campaign diagnostics - /diagnostics/campaigns/issues

    Documentation: https://advertising.amazon.com/API/docs/en-us/campaign-diagnostics

    .. deprecated:: 2.3.0

        Retired on 1 December 2025. New callers cannot onboard since 20 June 2025.
    """

    @sp_endpoint('/diagnostics/campaigns/issues', method='POST',
                 headers=['Amazon-Advertising-API-Scope'])
    def post_campaign_issues(self, **kwargs) -> ApiResponse:
        r"""
        Creates the issues that affect a set of campaigns. Read only.

        Request Body [Required]
            | **campaignIdsList** (list): one to fifty campaign identifiers.

        Request Body [Optional]
            | **includeOnlyActive** (bool): enabled entities only. Default
            |   ``false``, which returns enabled and paused.
            | **issueTypeFilter** (list): up to three issue types; by default
            |   every type is returned.
            | **severityFilter** (list): ``CRITICAL`` or ``WARNING``.
            | **locale** (str): language of the messages, ``en_US`` by default.
            | **maxIssuesPerCampaign** (int): default 100, maximum 1000.
            | **nextToken** (str): token from a previous answer.

        Returns
            ApiResponse with ``campaignDiagnosticsList`` (each entry carries
            ``campaignId`` and ``issuesList``), ``errorsList`` and ``nextToken``.
            The success status is ``207``, not ``200``.
        """
        media_type = 'application/vnd.campaigndiagnosticsissues.v1+json'
        headers = {'Accept': media_type, 'Content-Type': media_type}
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path')),
                             data=body, params=kwargs, headers=headers)
