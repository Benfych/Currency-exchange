import sqlite3 as sql

with sql.connect("test.db") as connect:

    connect.execute("""
                    CREATE TABLE IF NOT EXIST Currencies
                    (
                        ID       INTEGER PRIMARY KEY AUTO_INCREAMENT,
                        CODE     VARCHAR(3),
                        FullName VARCHAR(256),
                        Sign     VARCHAR(256),
                    )
                    """ )

    connect.execute("""
                    CREATE TABLE IF NOT EXIST ExchangeRates
                    (
                        ID               INTEGER PRIMARY KEY AUTO_INCREAMENT,
                        BaseCurrencyId   INTEGER,
                        TargetCurrencyId INTEGER,
                        Rate             Decimal(6),
                    )
                    """)

    connect.execute("""""")


