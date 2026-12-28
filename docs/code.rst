From Code
=========

Pass a ``dict`` to the client and it overrides every other source: when
credentials come from code, environment variables and ``credentials.yml``
are ignored. The OAuth trio is required; the identifiers are optional,
carry the ones the account has.

.. code-block:: python

    import logging

    from ad_api.api import ads_api_v1
    from ad_api.base import AdvertisingApiException

    credentials = dict(
        refresh_token='your-refresh-token',
        client_id='your-client-id',
        client_secret='your-client-secret',
        profile_id='your-profile-id',
        # account_id='your-advertiser-account-id',      # optional
        # manager_account_id='your-manager-account-id',  # optional
    )

    try:
        result = ads_api_v1.Campaigns(credentials=credentials).query_campaigns(
            body={"adProductFilter": {"include": ["SPONSORED_PRODUCTS"]}}
        )
        logging.info(result.payload)
    except AdvertisingApiException as error:
        logging.error(error)

Choosing the account identifier
-------------------------------

When the dict carries several identifiers and a route accepts more than
one of them, the call picks with ``selector=``:

.. code-block:: python

    from ad_api.api import Billing

    api = Billing(credentials=credentials)

    api.invoice_summaries(body={}, selector="profile_id")   # one marketplace
    api.invoice_summaries(body={}, selector="account_id")   # every marketplace

With a single identifier the argument is unnecessary. The identifier
table, the default and the errors are in :doc:`config`; which header each
route sends is in :doc:`credential-headers`.
