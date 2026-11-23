from src.backend.DAO import SQliteCurrnciesDAO
from src.backend.model import CurrenciesModel

# Настройки сервера
ip = "127.0.0.1"
port = "8080"


#Конфиг всех сервисов

currencies_service_config = {
    "DAO": SQliteCurrnciesDAO,
    "model": [CurrenciesModel]
}





