"""Frequency groups /frequencyGroups/v1.

Contract: D16GFMApiFrequencyGroupV1 3.0, the *Frequency groups* entry at the first
level of *Amazon DSP*. Four operations over three paths: create, list, read and
patch. The read and the patch share ``/frequencyGroups/v1/{frequencyGroupId}``,
which is why the vendor tree counts the entry once.

Plain ``application/json`` throughout: no ``vnd`` type and no version to build.

Headers are all optional except the client id: ``Amazon-Advertising-API-Scope``,
``Amazon-Ads-AccountId`` and, on the list only,
``Amazon-Ads-Manager-AccountId``. The three the client knows are declared, so
``selector`` decides which travels.

Success codes differ per operation: ``201`` on create, ``200`` on list and read,
and ``204`` on patch, which returns no body.
"""

from ad_api.base import Client, sp_endpoint, fill_query_params, ApiResponse, Utils


class DspFrequencyGroups(Client):
    r"""Frequency groups - /frequencyGroups/v1

    Documentation: https://advertising.amazon.com/API/docs/en-us/dsp-frequency-group
    """

    @sp_endpoint('/frequencyGroups/v1', method='POST',
                 headers=['Amazon-Advertising-API-Scope',
                          'Amazon-Ads-AccountId'])
    def create_frequency_group(self, **kwargs) -> ApiResponse:
        r"""
        Creates a frequency group.

        Request Body [Required]
            The frequency group the contract publishes: its caps and the
            entities it applies to.

        Returns
            ApiResponse, ``201`` created.
        """
        headers = {'Accept': 'application/json',
                   'Content-Type': 'application/json'}
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path')),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/frequencyGroups/v1/list', method='POST',
                 headers=['Amazon-Advertising-API-Scope',
                          'Amazon-Ads-AccountId',
                          'Amazon-Advertising-API-Manager-Account'])
    def list_frequency_groups(self, **kwargs) -> ApiResponse:
        r"""
        Lists the frequency groups. Read only, ``POST`` because the filters go in
        the body.

        Request Body
            The filter body the contract publishes, or empty for all.

        Returns
            ApiResponse, ``200``, with the list and its pagination.

        Note
            This is the only route of the family that also accepts
            ``Amazon-Ads-Manager-AccountId``.
        """
        headers = {'Accept': 'application/json',
                   'Content-Type': 'application/json'}
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path')),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/frequencyGroups/v1/{}', method='GET',
                 headers=['Amazon-Advertising-API-Scope',
                          'Amazon-Ads-AccountId'])
    def get_frequency_group(self, frequencyGroupId, **kwargs) -> ApiResponse:
        r"""
        Reads one frequency group. Read only.

        Path Parameters

        - ``frequencyGroupId`` (str): the group. [required]

        Returns
            ApiResponse, ``200``.
        """
        headers = {'Accept': 'application/json'}
        return self._request(fill_query_params(kwargs.pop('path'), frequencyGroupId),
                             params=kwargs, headers=headers)

    @sp_endpoint('/frequencyGroups/v1/{}', method='PATCH',
                 headers=['Amazon-Advertising-API-Scope',
                          'Amazon-Ads-AccountId'])
    def update_frequency_group(self, frequencyGroupId, **kwargs) -> ApiResponse:
        r"""
        Updates a frequency group. A ``PATCH`` on the same path the read uses.

        Path Parameters

        - ``frequencyGroupId`` (str): the group. [required]

        Request Body [Required]
            The fields to change.

        Returns
            ApiResponse, **204**, with **no body**. Do not read the payload here.
        """
        headers = {'Accept': 'application/json',
                   'Content-Type': 'application/json'}
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path'), frequencyGroupId),
                             data=body, params=kwargs, headers=headers)
