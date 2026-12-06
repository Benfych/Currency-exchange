import sqlite3 as sql

def init_db():
    with sql.connect("test.db") as db:
        cursor = db.cursor()
        cursor.execute("""
                        CREATE TABLE IF NOT EXISTS Currencies
                        (
                            ID       INTEGER PRIMARY KEY AUTOINCREMENT,
                            Code     VARCHAR(3),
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
                            Rate             Decimal(6),
                            FOREIGN KEY (BaseCurrencyId) REFERENCES Currencies(ID)
                            FOREIGN KEY (TargetCurrencyId) REFERENCES Currencies(ID)
                        );
                        """)
        cursor.close()



