
from logger_config import logger

from extract import extract_data

def main():

    try:
        logger.info("Migration Started")

        # Extract data
        df = extract_data()

        logger.info("Data Extracted Successfully")

        # पुढे Transform आणि Load करायचे आहेत

        logger.info("Migration Completed Successfully")

    except Exception:

        logger.exception("Migration Failed")


if __name__ == "__main__":
    main()
