import sqlite3 as sql

def init_db():
    connect = sql.connect("test.db")
    cursor = sql.connect("test.db").cursor()
    cursor.execute("""
                    CREATE TABLE IF NOT EXISTS Currencies
                    (
                        ID       INTEGER PRIMARY KEY AUTOINCREMENT,
                        CODE     VARCHAR(3),
                        FullName VARCHAR(256),
                        Sign     VARCHAR(256)
                    );
                    """ )

    cursor.execute("""
                    CREATE TABLE IF NOT EXISTS ExchangeRates
                    (
                        ID               INTEGER PRIMARY KEY AUTOINCREMENT,
                        BaseCurrencyId   INTEGER,
                        TargetCurrencyId INTEGER,
                        Rate             Decimal(6)
                    );
                    """)

    # connect.execute("""
    #                 INSERT INTO Currencies (CODE, FullName, Sign) VALUES ('3', "Euro", "$")
    #                 """)

    connect.commit()
    cursor.close()



