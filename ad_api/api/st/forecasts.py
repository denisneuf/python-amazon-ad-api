"""Sponsored TV /st/forecasts.

Contract: Sponsored TV 3.0, ``/st/forecasts``. Every route needs the profile
scope, so each one declares ``Amazon-Advertising-API-Scope``; the body media
type is ``stForecast.v<version>+json``.

``Prefer`` is not an identity header.
"""

from ad_api.base import Client, sp_endpoint, ApiResponse, Utils


class Forecasts(Client):
    r"""Sponsored TV - /st/forecasts"""

    @sp_endpoint('/st/forecasts', method='POST', headers=['Amazon-Advertising-API-Scope'])
    def forecast(self, version: int = 1, prefer: str = '', **kwargs) -> ApiResponse:
        r"""
        Asks for a performance forecast of a Sponsored TV configuration.

        Request Body [Required]
            | **adGroup**, **campaign**, **creative** (objects).
            | **ads** (list): 1 to 100 product ads.
            | **locationTargetingClauses** (list).

        Keyword Args

        - ``version`` (int): media type version. Defaults to 1.

        Returns
            ApiResponse with the forecast.
        """
        schema = 'application/vnd.stForecast.v' + str(version) + '+json'
        headers = {'Accept': schema, 'Content-Type': schema}
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(kwargs.pop('path'), data=body, params=kwargs, headers=headers)
