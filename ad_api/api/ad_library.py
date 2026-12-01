"""Ad library /adRepository.

Contract: Ad Library API 3.0. Two routes and both speak
``application/vnd.adsrepository.v1.1+json``. This is the public ads library,
not the ads of one advertiser: the only header it needs is
``Amazon-Advertising-API-ClientId``, with no scope and no account.
"""

from ad_api.base import Client, sp_endpoint, fill_query_params, ApiResponse, Utils


class AdLibrary(Client):
    r"""Ad library - /adRepository/ads

    Documentation: https://advertising.amazon.com/API/docs/en-us/ad-library
    """

    @sp_endpoint('/adRepository/ads/list', method='POST', headers=[])
    def list_ads(self, version: str = "1.1", **kwargs) -> ApiResponse:
        r"""
        Lists the ads already delivered, with filters. Read only.

        Request Body, all optional
            | **advertiserName** (str): the advertiser to look for.
            | **nameMatchType** (str): ``CONTAINS`` or ``EXACT_MATCH``. Without
            |   it the match is loose: ``Nike`` also returns ``Nikena``.
            | **advertisementPurpose** (str): the product, service or brand
            |   inside the ad.
            | **siteName** (str): the Amazon site, such as ``amazon.es``.
            | **isRestricted** (bool): paused, removed or suppressed ads.
            | **deliveryAfterDateUtc** (str): ``YYYY-MM-DD``, UTC.
            | **deliveryBeforeDateUtc** (str): ``YYYY-MM-DD``, UTC.
            | **maxResults** (int): default 10, from 1 to 1000.
            | **nextToken** (str): token from a previous answer.

        Keyword Args

        - ``version`` (str): media type version. Defaults to ``1.1``. [optional]

        Returns
            ApiResponse with ``ads``, ``nextToken`` and ``totalResults``. Each
            ad carries ``id``, ``type`` (``AD`` or
            ``AFFILIATE_MARKETING_CONTENT``), ``advertiserName``,
            ``advertisementPurpose``, ``contentUrls``, ``contents``,
            ``deliveryAfterDateUtc``, ``isRestricted``, ``recipientsBreakdown``
            and ``subjectMatterUrl``. Fields the library does not have arrive
            as ``NOT_AVAILABLE``.
        """
        media_type = 'application/vnd.adsrepository.v' + version + '+json'
        headers = {'Accept': media_type, 'Content-Type': media_type}
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path')),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/adRepository/ads/{}', method='GET', headers=[])
    def get_ad(self, adId, version: str = "1.1", **kwargs) -> ApiResponse:
        r"""
        Gets one ad of the library by its id. Read only.

        Path Parameters

        - ``adId`` (str): the ``id`` a list entry carries, such as
          ``amzn1.vse.video.<uuid>``. [required]

        Keyword Args

        - ``version`` (str): media type version. Defaults to ``1.1``. [optional]

        Returns
            ApiResponse with ``ad``, the same shape a list entry has.
        """
        media_type = 'application/vnd.adsrepository.v' + version + '+json'
        headers = {'Accept': media_type}
        return self._request(fill_query_params(kwargs.pop('path'), adId),
                             params=kwargs, headers=headers)

