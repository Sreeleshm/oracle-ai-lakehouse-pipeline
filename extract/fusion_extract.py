import base64
import os
import requests
import xml.etree.ElementTree as ET
import pandas as pd

from config.fusion_config import *
from utils.logger import logger


def build_request():

    return f"""<?xml version="1.0" encoding="UTF-8"?>

<soapenv:Envelope
    xmlns:soapenv="http://schemas.xmlsoap.org/soap/envelope/"
    xmlns:pub="http://xmlns.oracle.com/oxp/service/PublicReportService"
    xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">

    <soapenv:Header/>

    <soapenv:Body>

        <pub:runReport>

            <pub:reportRequest>

                <pub:attributeCalendar xsi:nil="true"/>
                <pub:attributeFormat>{OUTPUT_FORMAT}</pub:attributeFormat>
                <pub:attributeLocale xsi:nil="true"/>
                <pub:attributeTemplate xsi:nil="true"/>
                <pub:attributeTimezone xsi:nil="true"/>
                <pub:attributeUILocale xsi:nil="true"/>
                <pub:byPassCache>false</pub:byPassCache>
                <pub:dynamicDataSource xsi:nil="true"/>
                <pub:flattenXML>false</pub:flattenXML>
                <pub:parameterNameValues xsi:nil="true"/>
                <pub:reportAbsolutePath>{REPORT_PATH}</pub:reportAbsolutePath>
                <pub:reportData xsi:nil="true"/>
                <pub:reportOutputPath xsi:nil="true"/>
                <pub:reportRawData xsi:nil="true"/>
                <pub:sizeOfDataChunkDownload>-1</pub:sizeOfDataChunkDownload>

            </pub:reportRequest>

            <pub:userID>{USERNAME}</pub:userID>

            <pub:password>{PASSWORD}</pub:password>

        </pub:runReport>

    </soapenv:Body>

</soapenv:Envelope>
"""


def execute_report():

    headers = {
        "Content-Type": "text/xml;charset=UTF-8"
    }

    logger.info("Calling Fusion SOAP Service...")

    response = requests.post(
        SOAP_ENDPOINT,
        headers=headers,
        data=build_request(),
        auth=(USERNAME, PASSWORD),
        timeout=120
    )

    print("HTTP Status :", response.status_code)

    response.raise_for_status()

    return response.text


def save_csv(response_xml):

    root = ET.fromstring(response_xml)

    #Check For SOAP Error
    for elem in root.iter():
        if elem.tag.endswith("faultstring"):
            raise Exception(f"Fusion SOAP Error : {elem.text}")

    # Find reportBytes
    report = None

    for elem in root.iter():

        if elem.tag.endswith("reportBytes"):

            report = elem

            break

    if report is None:

        print("\nAvailable XML Tags\n")

        for elem in root.iter():

            print(elem.tag)

        raise Exception("reportBytes not found in SOAP response.")

    logger.info("Report Bytes Found.")

    print("\nFirst 100 characters of Base64\n")

    print(report.text[:100])

    # Decode Base64

    csv_bytes = base64.b64decode(report.text)

    os.makedirs("csv/fusion", exist_ok=True)

    report_name = os.path.basename(REPORT_PATH)

    report_name = report_name.replace(".xdo", "")

    filename = f"csv/fusion/{report_name}.csv"

    with open(filename, "wb") as file:

        file.write(csv_bytes)

    logger.info(f"CSV saved successfully : {filename}")

    return filename


def csv_to_parquet(csv_file):

    df = pd.read_csv(csv_file)

    os.makedirs("parquet/fusion", exist_ok=True)

    parquet_file = csv_file.replace(
        "csv/fusion",
        "parquet/fusion"
    ).replace(".csv", ".parquet")

    df.to_parquet(
        parquet_file,
        index=False
    )

    logger.info(f"Parquet created : {parquet_file}")

    return parquet_file


def download_report():

    logger.info("Downloading Fusion Report...")

    response_xml = execute_report()

    csv_file = save_csv(response_xml)

    parquet_file = csv_to_parquet(csv_file)

    return parquet_file
