import logging

from ad_api.api import ads_api_v1
from ad_api.base import AdvertisingApiException

logging.basicConfig(level=logging.INFO, format="%(asctime)s:%(levelname)s:%(message)s")

try:
    # Credentials come from credentials.yml; leaving account empty uses
    # the 'default' account. Pass account="another_account" for another one.
    result = ads_api_v1.Campaigns().query_campaigns(body={
        "adProductFilter": {
            "include": ["SPONSORED_PRODUCTS"]
        }
    })

    logging.info("status: %s", result.status_code)
    logging.info(result.payload)

except AdvertisingApiException as e:
    logging.error(e)
