"""Record management /v2/dp.

Contract: Amazon Ads API for Data Providers 3.0, the *Record management* child
of *Data provider*. Four routes under ``/v2/dp``: audience metadata CRUD and the
two ``PATCH`` routes that add or remove audiences and users.

The contract asks for no identity header. It lists only ``Authorization``,
``Amazon-Advertising-API-ClientId`` and ``Content-Type``, so the decorators carry
``headers=[]`` and neither a profile nor an account travels: the
``advertiserId`` goes inside the body.
"""

from ad_api.base import Client, sp_endpoint, fill_query_params, ApiResponse, Utils


class RecordManagement(Client):
    r"""Record management - /v2/dp

    Documentation: https://advertising.amazon.com/API/docs/en-us/data-provider/openapi
    """

    @sp_endpoint('/v2/dp/audiencemetadata/', method='POST', headers=[])
    def create_audience_metadata(self, **kwargs) -> ApiResponse:
        r"""
        Creates audience metadata for a data provider.

        Request Body [Required]
            The audience metadata the contract publishes: its name and the
            advertiser it belongs to.

        Returns
            ApiResponse with the created metadata.
        """
        headers = {'Accept': 'application/json',
                   'Content-Type': 'application/json'}
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path')),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/v2/dp/audiencemetadata/{}', method='PUT', headers=[])
    def update_audience_metadata(self, audienceId, **kwargs) -> ApiResponse:
        r"""
        Updates audience metadata.

        Path Parameters

        - ``audienceId`` (int): the audience, an int64. [required]

        Request Body [Required]
            The metadata to replace.

        Returns
            ApiResponse with the metadata.
        """
        headers = {'Accept': 'application/json',
                   'Content-Type': 'application/json'}
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path'), audienceId),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/v2/dp/audiencemetadata/{}', method='GET', headers=[])
    def get_audience_metadata(self, audienceId, **kwargs) -> ApiResponse:
        r"""
        Reads audience metadata. Read only.

        Path Parameters

        - ``audienceId`` (int): the audience, an int64. [required]

        Returns
            ApiResponse with the metadata. An unknown id answers ``404`` with
            ``The audienceId is not found``, naming the field.
        """
        headers = {'Accept': 'application/json'}
        return self._request(fill_query_params(kwargs.pop('path'), audienceId),
                             params=kwargs, headers=headers)

    @sp_endpoint('/v2/dp/audience', method='PATCH', headers=[])
    def patch_audience(self, **kwargs) -> ApiResponse:
        r"""
        Adds or removes audiences on records.

        Request Body [Required]
            | **patches** (list): each entry carries ``op`` (``add`` or
            |   ``remove``), ``path`` in the form
            |   ``/<recordIdType>-<recordIdValue>/audiences``, and the values.

        Returns
            ApiResponse with the outcome.
        """
        headers = {'Accept': 'application/json',
                   'Content-Type': 'application/json'}
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path')),
                             data=body, params=kwargs, headers=headers)

    @sp_endpoint('/v2/dp/users', method='PATCH', headers=[])
    def patch_users(self, **kwargs) -> ApiResponse:
        r"""
        Adds or removes users, with the audiences and advertiser each one
        belongs to.

        Request Body [Required]
            | **users** (list): each entry carries ``userId`` as an object with
            |   ``type`` (``COOKIE``, ``MAID`` or ``EXTERNAL_USER_ID``) and
            |   ``value``, plus its ``advertiserId`` and audiences.

        Returns
            ApiResponse with the outcome.

        Note
            This route spells the client header
            ``Amazon-Advertising-API-ClientID`` with ``ID`` in capitals while
            its siblings use ``ClientId``. HTTP header names are
            case-insensitive, so the one the client sends works.
        """
        headers = {'Accept': 'application/json',
                   'Content-Type': 'application/json'}
        body = Utils.convert_body(kwargs.pop('body'), False)
        return self._request(fill_query_params(kwargs.pop('path')),
                             data=body, params=kwargs, headers=headers)
