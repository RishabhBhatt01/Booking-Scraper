import argparse
import logging
import os
from datetime import datetime

from src.config import load_config
from src.fetcher import RateLimiter, get_stay_dates
from src.scraper import scrape_date
from src.writer import ist_timestamp, write_csv


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--config", required=True)
    args = parser.parse_args()

    config = load_config(args.config)
    os.makedirs(config["output_dir"], exist_ok=True)
    os.makedirs(config["log_dir"], exist_ok=True)

    stamp = datetime.now().strftime("%Y%m%d_%H%M")
    logging.basicConfig(
        filename=f"{config['log_dir']}/run_{stamp}.log",
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(message)s",
    )

    limiter = RateLimiter(config["delay_seconds"])
    timestamp = ist_timestamp()
    all_rows = []

    for checkin, checkout in get_stay_dates(config):
        rows = scrape_date(config, limiter, checkin, checkout, timestamp)
        all_rows.extend(rows)
        logging.info("%s: %d row(s), status=%s", checkin, len(rows), rows[0]["status"])
        print(checkin, rows[0]["status"])

    path = f"{config['output_dir']}/zostel_inventory_{stamp}.csv"
    write_csv(all_rows, path)
    logging.info("Wrote %d rows to %s", len(all_rows), path)
    print("Saved", path)


if __name__ == "__main__":
    main()