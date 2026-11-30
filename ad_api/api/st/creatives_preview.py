"""Sponsored TV /st/creatives/preview.

Contract: Sponsored TV 3.0, ``/st/creatives/preview``. Every route needs the profile
scope, so each one declares ``Amazon-Advertising-API-Scope``; the body media
type is ``stCreativesPreview.v<version>+json``.

``Prefer`` is not an identity header.
"""

from ad_api.base import Client, sp_endpoint, ApiResponse, Utils


class CreativesPreview(Client):
    r"""Sponsored TV - /st/creatives/preview"""

    @sp_endpoint('/st/creatives/preview', method='POST', headers=['Amazon-Advertising-API-Scope'])
    def preview_creative(self, version: int = 1, prefer: str = '', **kwargs) -> ApiResponse:
        r"""
        Previews a Sponsored TV creative.

        Request Body [Required]
            | **previewConfiguration** (object) [required].
            | **creativeId** (string) [optional]: either this or **assetProperties**.
            | **assetProperties** (object) [optional]: alternative to ``creativeId``; the two cannot be combined.

        Keyword Args

        - ``version`` (int): media type version. Defaults to 1.

        Returns
            ApiResponse with the preview.
        """
        schema = 'application/vnd.stCreativesPreview.v' + str(version) + '+json'
        headers = {'Accept': schema, 'Content-Type': schema}
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'), data=body, params=kwargs, headers=headers)
