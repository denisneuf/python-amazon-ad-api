"""DSP ad creative association /dsp/v1/adCreatives/associations/adGroups.

Contract: DSP Ad Creative Association API V1 3.0, the second child of
*Creative management*. Six operations over five paths: the PATCH and the POST
share one, which is why the vendor tree counts five.

**The media types have no version at all.** They are fixed names, and one of them
carries a typo from the contract itself: ``dspadcreativeassocation...``, with a
single ``c`` in *association*. It is spelled that way in every route, so it is
copied verbatim. Do not correct it: the service answers what it answers.

The two ``list`` routes use a ``...listeligiblecreatives`` type and a
``dspcreativeAssociationModeration.v1`` type, the only one here with a version.

``Amazon-Advertising-API-ClientId`` and ``Amazon-Ads-AccountId`` are required,
``Scope`` is optional.

207 on the create, the update and the delete; 200 on the three reads.
"""

from ad_api.base import Client, sp_endpoint, fill_query_params, ApiResponse, Utils


class DspAdCreativeAssociation(Client):
    r"""DSP ad creative association - /dsp/v1/adCreatives/associations/adGroups

    Documentation: https://advertising.amazon.com/API/docs/en-us/dsp-ad-creative-association
    """

    @sp_endpoint('/dsp/v1/adCreatives/associations/adGroups', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def create_associations(self, **kwargs) -> ApiResponse:
        r"""
        Associates creatives with an ad group.

        Keyword Args

        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, **207** multi-status, one per association.
        """
        media_type = 'application/vnd.dspadcreativeassocationadgroupresource+json'
        headers = {"Accept": media_type, "Content-Type": media_type}
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/v1/adCreatives/associations/adGroups', method='PATCH',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def update_associations(self, **kwargs) -> ApiResponse:
        r"""
        Updates the associations of an ad group. Same path as the create.

        Keyword Args

        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, **207** multi-status.
        """
        media_type = 'application/vnd.dspadcreativeassocationadgroupresource+json'
        headers = {"Accept": media_type, "Content-Type": media_type}
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/v1/adCreatives/associations/adGroups/delete', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def delete_associations(self, **kwargs) -> ApiResponse:
        r"""
        Removes associations. A POST with ``/delete``: the list goes in the body.

        Keyword Args

        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, **207** multi-status.
        """
        media_type = 'application/vnd.dspadcreativeassocationadgroupresource+json'
        headers = {"Accept": media_type, "Content-Type": media_type}
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/v1/adCreatives/associations/adGroups/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def list_associations(self, **kwargs) -> ApiResponse:
        r"""
        Lists the creatives associated with an ad group. Read only.

        Keyword Args

        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, ``200``, with the associations.
        """
        media_type = 'application/vnd.dspadcreativeassocationadgroupresource+json'
        headers = {"Accept": media_type, "Content-Type": media_type}
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/v1/adCreatives/associations/adGroups/eligibleCreatives/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def list_eligible_creatives(self, **kwargs) -> ApiResponse:
        r"""
        Lists the creatives that can still be associated with an ad group. Read
        only. Its media type is the only one of the family with a different name.

        Keyword Args

        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, ``200``, with the eligible creatives.
        """
        media_type = 'application/vnd.dspadcreativeassocationadgrouplisteligiblecreativesresource+json'
        headers = {"Accept": media_type, "Content-Type": media_type}
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/dsp/v1/adCreatives/associations/adGroups/moderations/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope', 'Amazon-Ads-AccountId'])
    def list_moderations(self, **kwargs) -> ApiResponse:
        r"""
        Lists the moderation status of the creatives on an ad group. Read only.

        Keyword Args

        - ``selector`` (str): ``profile_id`` or ``account_id``. [optional]

        Returns
            ApiResponse, ``200``, with the moderation status.

        Note
            This is the only route of the family whose media type carries a
            version: ``vnd.dspcreativeAssociationModeration.v1``.
        """
        media_type = 'application/vnd.dspcreativeAssociationModeration.v1+json'
        headers = {"Accept": media_type, "Content-Type": media_type}
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'),
                             data=body, params=kwargs, headers=headers)
