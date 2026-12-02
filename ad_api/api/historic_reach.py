"""Historic reach /mediaPlan/historicalReachCurves and /mediaPlan/v2.

Contract: Media Insights Hub 3.0, the *Historic reach* family of *Media
Planning*. Five ``POST`` and ``GET`` routes across two prefixes: the two ``list``
routes live under ``/mediaPlan/historicalReachCurves`` and speak
``application/vnd.mediaplanhistoricalreachcurves.v1+json``; the report routes
live under ``/mediaPlan/v2`` and speak plain ``application/json``. Errors come
as ``application/vnd.error.v1+json`` on the v1 lists.

Header: ``Amazon-Advertising-API-ClientId`` is required; the contract lists
``Amazon-Ads-AccountId``, the DSP advertiser id, and
``Amazon-Advertising-API-Scope`` as optional. Both identity headers are
declared, so a DSP caller can send the account id and a profile caller the
scope; ``selector`` picks one.

The two ``list`` routes require a ``targeting`` object and, inside it,
``geography``. Sending a body without it answers
``400 Value null at targeting failed to satisfy constraint``, which reads
like an access problem and is not one. With it, the route answers ``200``.
"""

from ad_api.base import Client, sp_endpoint, fill_query_params, ApiResponse, Utils


class HistoricReach(Client):
    r"""Historic reach - /mediaPlan

    Documentation: https://advertising.amazon.com/API/docs/en-us/historic-reach
    """

    @sp_endpoint('/mediaPlan/historicalReachCurves/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope',
                          'Amazon-Ads-AccountId'])
    def list_historical_reach_curves(self, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Lists the historic reach curves of the account. Read only.

        Request Body [Required]
            | **targeting** (dict): at least ``geography``, such as ``ES``.
            |   It also takes ``channels``, ``demographics`` and ``reachType``
            |   (``INDIVIDUALS`` or ``HOUSEHOLDS``).

        Request Body [Optional]
            | **month** (str): ``MM/YYYY``. Defaults to the most recent month the
            |   geography has.
            | **maxResults** (int): default 1000, from 1 to 1000.
            | **nextToken** (str): token from a previous answer.

        Keyword Args

        - ``version`` (str): media type version. Defaults to ``1``. [optional]

        Returns
            ApiResponse with ``historicalReachCurves`` and ``totalResults``.
        """
        media_type = ('application/vnd.mediaplanhistoricalreachcurves.v'
                      + version + '+json')
        headers = {'Accept': media_type, 'Content-Type': media_type}
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path')),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/mediaPlan/historicalReachCurvesMetadata/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope',
                          'Amazon-Ads-AccountId'])
    def list_historical_reach_curve_metadata(self, version: str = "1", **kwargs) -> ApiResponse:
        r"""
        Lists the metadata of the historic reach curves. Read only.

        Request Body
            The list body the contract publishes for this resource.

        Keyword Args

        - ``version`` (str): media type version. Defaults to ``1``. [optional]

        Returns
            ApiResponse with the metadata.
        """
        media_type = ('application/vnd.mediaplanhistoricalreachcurves.v'
                      + version + '+json')
        headers = {'Accept': media_type, 'Content-Type': media_type}
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path')),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/mediaPlan/v2/historicalReachCurves', method='POST',
                 headers=['Amazon-Advertising-API-Scope',
                          'Amazon-Ads-AccountId'])
    def create_historical_reach_curve_report(self, **kwargs) -> ApiResponse:
        r"""
        Asks for a historic reach curve report. It is asynchronous: the answer
        carries a ``reportId`` and its state is read with
        ``get_historical_reach_curve_report_status``.

        Request Body [Required]
            The report body the contract publishes.

        Returns
            ApiResponse with the created report.
        """
        headers = {'Accept': 'application/json',
                   'Content-Type': 'application/json'}
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path')),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/mediaPlan/v2/historicalReachCurves/{}', method='GET',
                 headers=['Amazon-Advertising-API-Scope',
                          'Amazon-Ads-AccountId'])
    def get_historical_reach_curve_report(self, reportId, **kwargs) -> ApiResponse:
        r"""
        Reads a historic reach curve report. Read only.

        Path Parameters

        - ``reportId`` (str): the report. [required]

        Keyword Args

        - ``maxResults`` (int): page size. [optional]
        - ``nextToken`` (str): token from a previous answer. [optional]

        Returns
            ApiResponse with the report rows.
        """
        headers = {'Accept': 'application/json'}
        return self._request(fill_query_params(kwargs.pop('path'), reportId),
                             params=kwargs, headers=headers)

    @sp_endpoint('/mediaPlan/v2/historicalReachCurves/{}/status', method='GET',
                 headers=['Amazon-Advertising-API-Scope',
                          'Amazon-Ads-AccountId'])
    def get_historical_reach_curve_report_status(self, reportId, **kwargs) -> ApiResponse:
        r"""
        Reads the state of a report: whether it is still being built or ready to
        be fetched. Read only.

        Path Parameters

        - ``reportId`` (str): the report. [required]

        Returns
            ApiResponse with the status.
        """
        headers = {'Accept': 'application/json'}
        return self._request(fill_query_params(kwargs.pop('path'), reportId),
                             params=kwargs, headers=headers)
