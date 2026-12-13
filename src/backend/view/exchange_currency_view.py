import json

class ExchangeCurrencyView:
    """
    View для Currencies, сереализует успешные ответы и с ошибкой

    Принимает на вход объект dataclass data_object формата:

    Dataclass:
        response_code: int
        data: list[set[]]

    и сереализует data в JSON

    Формат JSON успешного ответы:
        {
            "id": 0,
            "baseCurrency": {
                "id": 0,
                "name": "United States dollar",
                "code": "USD",
                "sign": "$"
            },
            "targetCurrency": {
                "id": 1,
                "name": "Euro",
                "code": "EUR",
                "sign": "€"
            },
            "rate": 0.99
        }

    Формат JSON ответы с ошибкой:
        {
          "error": "Bad request",
          "message": "База данных недоступна",
        }

    """

    @staticmethod
    def to_json_success(data):
        print(data)
        response_sample = {
                            "baseCurrency": {
                                "id": data[0][2],
                                "code": data[0][4],
                                "name": data[0][3],
                                "sign": data[0][5],
                            },
                            "targetCurrency": {
                                "id": data[1][2],
                                "name": data[1][4],
                                "code": data[1][3],
                                "sign": data[1][5]
                            },
                            "rate": data[2][0],
                            "amount": data[2][1],
                            "convertedAmount": data[2][2],
                            }
        result_json = json.dumps(response_sample, ensure_ascii=False, indent=2)
        print(result_json)
        return result_json


    @staticmethod
    def to_json_error(data):
        response_sample = {
                            "error": data[0][0],
                            "message": data[0][1],
                          }
        result_json = json.dumps(response_sample, ensure_ascii=False, indent=2)
        return result_json

