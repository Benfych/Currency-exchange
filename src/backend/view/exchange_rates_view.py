import json

class ExchangeRatesView:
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
        result_list = []
        data = ExchangeRatesView.sorted_data(data)
        for n in range(0, len(data) - 1, 2):
            response_sample = {
                                "id": data[n][2],
                                "baseCurrency": {
                                    "id": data[n][4],
                                    "code": data[n][5],
                                    "name": data[n][6],
                                    "sign": data[n][7],
                                },
                                "targetCurrency": {
                                    "id": data[n+1][4],
                                    "code": data[n+1][5],
                                    "name": data[n+1][6],
                                    "sign": data[n+1][7],
                                },
                                "rate": data[n][3]
                                }

            result_list.append(response_sample)
        result_json = json.dumps(result_list, ensure_ascii=False, indent=2)
        return result_json

    @staticmethod
    def to_json_error(data):
        response_sample = {
                            "error": data[0][0],
                            "message": data[0][1],
                          }
        result_json = json.dumps(response_sample, ensure_ascii=False, indent=2)
        return result_json

    @staticmethod
    def sorted_data(data):
        for n in range(0, len(data) - 1, 2):
            if data[n][0] != data[n][4]:
                data[n], data[n + 1] = data[n+1], data[0]
        return data