import sqlite3
import pandas as pd
try:

    sqliteConnection = sqlite3.connect('../databases/Chinook_Sqlite.sqlite')
    cursor = sqliteConnection.cursor()
    print('DB Init')

    query = 'SELECT *FROM InvoiceLine LIMIT 5;'
    cursor.execute(query)

    df = pd.DataFrame(cursor.fetchall())
    print(df)

    cursor.close()

except sqlite3.Error as error:
    print('Error occurred - ', error)
finally:
    if sqliteConnection:
        sqliteConnection.close()
        print('SQLite Connection closed')




import sqlite3
import pandas as pd

try:
    sqliteConnection = sqlite3.connect('../databases/Chinook_Sqlite.sqlite')
    cursor = sqliteConnection.cursor()
    print('DB Init')

    query = 'SELECT * FROM InvoiceLine LIMIT 5;'
    cursor.execute(query)

    # Lấy dữ liệu
    rows = cursor.fetchall()

    # Lấy tên cột từ cursor.description
    col_names = [desc[0] for desc in cursor.description]

    # Tạo DataFrame với tên cột đúng
    df = pd.DataFrame(rows, columns=col_names)
    print(df)

    cursor.close()

except sqlite3.Error as error:
    print('Error occurred - ', error)
finally:
    if sqliteConnection:
        sqliteConnection.close()
        print('SQLite Connection closed')


import sqlite3
import pandas as pd

try:
    sqliteConnection = sqlite3.connect('../databases/Chinook_Sqlite.sqlite')
    cursor = sqliteConnection.cursor()
    print('DB Init')

    query = '''
        SELECT 
            il.InvoiceLineId,
            il.InvoiceId,
            t.Name AS TrackName,
            il.UnitPrice,
            il.Quantity,
            (il.UnitPrice * il.Quantity) AS Total
        FROM InvoiceLine il
        JOIN Track t ON il.TrackId = t.TrackId
        LIMIT 10;
    '''
    cursor.execute(query)

    # Lấy dữ liệu
    rows = cursor.fetchall()

    # Lấy tên cột từ cursor.description
    col_names = [desc[0] for desc in cursor.description]

    # Tạo DataFrame với tên cột
    df = pd.DataFrame(rows, columns=col_names)
    print(df)

    cursor.close()

except sqlite3.Error as error:
    print('Error occurred - ', error)
finally:
    if sqliteConnection:
        sqliteConnection.close()
        print('SQLite Connection closed')
