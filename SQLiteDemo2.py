import sqlite3
import pandas as pd

def customers_with_min_invoices_and_value(db_path, N=5):
    try:
        sqliteConnection = sqlite3.connect(db_path)
        cursor = sqliteConnection.cursor()

        query = '''
            SELECT 
                c.CustomerId,
                c.FirstName || ' ' || c.LastName AS CustomerName,
                c.Country,
                COUNT(i.InvoiceId) AS NumInvoices,
                SUM(i.Total) AS TotalValue
            FROM Customer c
            JOIN Invoice i ON c.CustomerId = i.CustomerId
            GROUP BY c.CustomerId, CustomerName, c.Country
            HAVING COUNT(i.InvoiceId) >= ?
            ORDER BY NumInvoices DESC, TotalValue DESC;
        '''

        cursor.execute(query, (N,))
        rows = cursor.fetchall()
        col_names = [desc[0] for desc in cursor.description]

        df = pd.DataFrame(rows, columns=col_names)
        cursor.close()
        return df

    except sqlite3.Error as error:
        print("Error occurred - ", error)
        return pd.DataFrame()

    finally:
        if sqliteConnection:
            sqliteConnection.close()
df_customers = customers_with_min_invoices_and_value("../databases/Chinook_Sqlite.sqlite", N=3)
print(df_customers)


