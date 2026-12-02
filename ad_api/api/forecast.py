"""Reach and performance forecasting /mediaPlan/v1.

Contract: Reach Planning Service 3.0. Five ``POST`` routes, plain
``application/json`` in body and answer, all of them under ``/mediaPlan/v1``, the
same prefix *Plan management* uses. It is the second child of *Media Planning*.

Three routes create work and answer **207**, not 200: ``reachForecasts``,
``deduplicatedReachForecasts`` and ``performanceForecasts``. The other two read:
``reachForecasts/list`` and ``reachForecasts/targets/list``.

Only ``Amazon-Advertising-API-ClientId`` is marked required in the contract;
the scope and the account headers are optional there. The scope is what
identifies the account in practice.
"""

from ad_api.base import Client, sp_endpoint, fill_query_params, ApiResponse, Utils


class Forecast(Client):
    r"""Forecast - reach and performance forecasting, /mediaPlan/v1

    Documentation: https://advertising.amazon.com/API/docs/en-us/reach-and-performance-forecasting
    """

    @sp_endpoint('/mediaPlan/v1/reachForecasts/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope'])
    def list_reach_forecasts(self, **kwargs) -> ApiResponse:
        r"""
        Lists the reach forecasts of the account. Read only.

        Request Body [Required]
            | **reachForecastIds** (list): one to a hundred UUIDs, from a
            |   previous create.

        Request Body [Optional]
            | **maxResults** (int): default 100, from 1 to 100.
            | **nextToken** (str): token from a previous answer.

        Returns
            ApiResponse with ``reachForecasts`` and ``nextToken``. An account
            without forecasts answers ``200`` with an empty list.
        """
        headers = {'Accept': 'application/json',
                   'Content-Type': 'application/json'}
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path')),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/mediaPlan/v1/reachForecasts', method='POST',
                 headers=['Amazon-Advertising-API-Scope'])
    def create_reach_forecast(self, **kwargs) -> ApiResponse:
        r"""
        Creates one or more reach forecasts. Answers **207**, the multi-status
        code, because each forecast can succeed or fail on its own.

        Request Body [Required]
            | **reachForecasts** (list): the forecasts to create.

        Request Body [Optional]
            | **commonTargets** (object): targets shared by every forecast in
            |   the request.

        Returns
            ApiResponse, one entry per forecast.
        """
        headers = {'Accept': 'application/json',
                   'Content-Type': 'application/json'}
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path')),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/mediaPlan/v1/deduplicatedReachForecasts', method='POST',
                 headers=['Amazon-Advertising-API-Scope'])
    def create_deduplicated_reach_forecasts(self, **kwargs) -> ApiResponse:
        r"""
        Creates reach forecasts that account for overlap with each other, so the
        combined reach is not double counted. Answers **207**.

        Request Body [Required]
            | **deduplicatedReachForecasts** (list): the forecasts to create.

        Returns
            ApiResponse, one entry per forecast.
        """
        headers = {'Accept': 'application/json',
                   'Content-Type': 'application/json'}
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path')),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/mediaPlan/v1/performanceForecasts', method='POST',
                 headers=['Amazon-Advertising-API-Scope'])
    def generate_performance_forecasts(self, **kwargs) -> ApiResponse:
        r"""
        Generates the performance forecast of a plan: impressions, clicks and
        the rest. Answers **207**.

        Request Body [Required]
            | **performanceForecasts** (list): what to forecast.

        Returns
            ApiResponse, one entry per forecast.
        """
        headers = {'Accept': 'application/json',
                   'Content-Type': 'application/json'}
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path')),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/mediaPlan/v1/reachForecasts/targets/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope'])
    def list_reach_forecast_targets(self, **kwargs) -> ApiResponse:
        r"""
        Lists the targets one reach forecast was built from. Read only.

        Request Body [Required]
            | **reachForecastId** (str): the forecast, a UUID.

        Request Body [Optional]
            | **maxResults** (int): page size.
            | **nextToken** (str): token from a previous answer.

        Returns
            ApiResponse with the targets and ``nextToken``.
        """
        headers = {'Accept': 'application/json',
                   'Content-Type': 'application/json'}
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path')),
                             data=body, params=kwargs, headers=headers)
