from db_init import cur
import pandas as pd


def createtable():
    with open('sql/recall.sql', 'r') as file:
        create_table_sql = file.read()
        print("Creating table with the following SQL command:", create_table_sql)
        cur.execute(create_table_sql)
    cur.connection.commit()
    print("Table created successfully.")

def read_data(file_path: str) -> pd.DataFrame:
    """
    Reads data from an Excel file and returns it as a DataFrame.
    
    :param file_path: Path to the Excel file.
    :return: DataFrame containing the data from the Excel file.
    """
    df = pd.read_excel(file_path)
    return df

def insert_data_to_db(df: pd.DataFrame):
    """
    Inserts data from a DataFrame into a specified table in the database.
    
    :param df: DataFrame containing the data to be inserted.
    :param table_name: Name of the table in the database where data will be inserted.
    """
    with open('sql/insertData.sql', 'r') as file:
        query=file.read()
    data=[]
    for index,row in df.iterrows():
        rowData=row.to_dict()
        data.append(tuple(rowData.values()))
    print("Inserting data into the database...")
    cur.executemany(query, data)
    print("Data inserted successfully.")

    # Commit the changes to the database
    cur.connection.commit()
    print("Changes committed to the database.")
if __name__ == "__main__":
    # Example usage
    createtable()
    df=read_data('data/raw/recalls-market-withdrawals-safety-alerts.xlsx')
    insert_data_to_db(df)