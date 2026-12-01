"""Moderation /moderation/results.

Contract: Moderation 3.0. One route, ``POST``, and the two media types do not
share a number: the request body is
``application/vnd.moderationresultsrequest.v4.1+json`` and the answer is
``application/vnd.moderationresultsresponse.v4.0+json``.

It returns the moderation status of an ad already created: approved, rejected,
still in progress or failed, with the policy violations behind a rejection and
the components they belong to.
"""

from ad_api.base import Client, sp_endpoint, fill_query_params, ApiResponse, Utils


class Moderation(Client):
    r"""Moderation - /moderation/results

    Documentation: https://advertising.amazon.com/API/docs/en-us/moderation
    """

    @sp_endpoint('/moderation/results', method='POST',
                 headers=['Amazon-Advertising-API-Scope'])
    def post_moderation_results(self, request_version: str = "4.1",
                                response_version: str = "4.0",
                                **kwargs) -> ApiResponse:
        r"""
        Reads the moderation results of an ad. Read only.

        Request Body [Required]
            | **adProgramType** (str): ``SB_PRODUCT_COLLECTION``,
            |   ``SB_STORE_SPOTLIGHT``, ``SB_VIDEO``, ``SPONSORED_DISPLAY`` or
            |   ``SPONSORED_PRODUCTS``.
            | **id** (str): the ad id, from the create routes.
            | **idType** (str): ``AD_ID`` today, the only value the contract has.
            | **maxResults** (int): one to ten.

        Request Body [Optional]
            | **moderationStatusFilter** (list): ``APPROVED``, ``FAILED``,
            |   ``IN_PROGRESS`` or ``REJECTED``.
            | **versionIdFilter** (list): up to 200 versions of the ad. Empty
            |   returns every version.
            | **nextToken** (str): token from a previous answer.

        Keyword Args

        - ``request_version`` (str): request media type version, ``4.1``.
          [optional]
        - ``response_version`` (str): answer media type version, ``4.0``.
          [optional]

        Returns
            ApiResponse with ``moderationResults`` and ``nextToken``. Each
            result carries ``id``, ``idType``, ``versionId``,
            ``moderationStatus``, ``policyViolations`` and
            ``componentModerationResults``, with one list per component type.
        """
        request_type = ('application/vnd.moderationresultsrequest.v'
                        + request_version + '+json')
        accept = ('application/vnd.moderationresultsresponse.v'
                  + response_version + '+json')
        headers = {'Accept': accept, 'Content-Type': request_type}
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path')),
                             data=body, params=kwargs, headers=headers)
