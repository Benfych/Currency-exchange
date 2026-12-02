from src.backend.DAO import sqlite_currencies_dao

# Настройки сервера
ip = "127.0.0.1"
port = "8080"


#Конфиг всех сервисов
currencies_model_config = {
    "DAO": sqlite_currencies_dao,
}






