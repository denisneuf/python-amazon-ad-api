"""Download a Sponsored Products campaign report as CSV.

Credentials come from credentials.yml (see the Credentials guide);
leaving account empty uses the 'default' account.
"""

import csv
import logging
import time
from datetime import date, timedelta

from ad_api.api.reports import Reports
from ad_api.base import AdvertisingApiException

logging.basicConfig(level=logging.INFO, format="%(asctime)s:%(levelname)s:%(message)s")

COLUMNS = ["date", "campaignId", "campaignName", "impressions", "clicks", "cost"]
end = date.today() - timedelta(days=1)
start = end - timedelta(days=13)

reports = Reports()
created = reports.post_report(body={
    "name": "sp-campaigns-example",
    "startDate": start.isoformat(),
    "endDate": end.isoformat(),
    "configuration": {
        "adProduct": "SPONSORED_PRODUCTS",
        "groupBy": ["campaign"],
        "columns": COLUMNS,
        "reportTypeId": "spCampaigns",
        "timeUnit": "DAILY",
        "format": "GZIP_JSON",
    },
})
report_id = created.payload["reportId"]
logging.info("report %s requested", report_id)

# Generation takes minutes, not seconds. While it runs, GET may answer
# 404 instead of a status; poll the same id, never re-create the report
# (a duplicate create answers 425). On 429, wait Retry-After seconds.
while True:
    try:
        report = reports.get_report(reportId=report_id).payload
    except AdvertisingApiException as error:
        if error.code == 404:
            logging.info("still generating")
            time.sleep(60)
            continue
        if error.code == 429:
            wait = int((error.headers or {}).get("Retry-After", 60))
            logging.info("throttled, waiting %s seconds", wait)
            time.sleep(wait)
            continue
        raise
    status = report.get("status")
    logging.info("status: %s", status)
    if status == "COMPLETED":
        break
    if status == "FAILED":
        raise RuntimeError(report.get("failureReason"))
    time.sleep(60)

# format="data" downloads, decompresses the GZIP_JSON and parses it.
rows = reports.download_report(url=report["url"], format="data").payload
logging.info("%s rows", len(rows))

with open("sp-campaigns.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=COLUMNS, extrasaction="ignore")
    writer.writeheader()
    writer.writerows(rows)
logging.info("wrote sp-campaigns.csv")
