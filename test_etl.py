'''
ETL Automation testing : Data vlidation from .csv file using Pytest framework.
'''

import pandas as pd
import pytest
import logging

logging.basicConfig(
    filename='etl_test.log',
    level=logging.INFO
)

#fixture parameter : Special pytest feature to provide test reusable df or objects
#Reusable setup object/provider
@pytest.fixture       #Prepare something before test execution and provide it to test functions
def target_df():
    return pd.read_csv("empty_file.csv")


#check total count in a csv file
def test_checkTotalCount(target_df):

    totalcount = len(target_df)#target_df.sum()

    logging.info(f"Total Count: {totalcount}")

    assert totalcount > 0, "No records found"
    print(f"count ={len(target_df)}")

#check uniqueness in primary key column
def test_uniqueness_check(target_df):
    total_count  = target_df["s no."].count()
    un_count = len(target_df["s no."].unique())
    assert total_count == un_count, "Primary key constraint in the file"


#check duplicates in a csv file
def test_checkDuplicate(target_df):

    count = target_df.duplicated().sum()

    logging.info(f"Duplicate Count: {count}")

    assert count == 0, "Duplicate records found"

#check for column validation in a csv
def test_validateColumns(target_df):

    expected_columns = [
        "s no.",
        "end_station_name",
        "num"
    ]

    actual_columns = list(target_df.columns)

    assert actual_columns == expected_columns, \
        "Column mismatch found"

#check nulls in a csv file
def test_checkNulls(target_df):

    null_count = target_df.isnull().sum().sum()

    logging.info(f"Null Count: {null_count}")

    assert null_count == 0, "Null values found"