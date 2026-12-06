import json

class CurrenciesView:
    """
    View для Currencies, сереализует успешные ответы и с ошибкой

    Принимает на вход объект dataclass data_object формата:

    Dataclass:
        response_code: int
        data: list[set[]]

    и сереализует data в JSON

    Формат JSON успешного ответы:
        [
            {
                "id": 0,
                "name": "United States dollar",
                "code": "USD",
                "sign": "$",
            },
        ]

    Формат JSON ответы с ошибкой:
         [
            {
              "error": "Bad request",
              "message": "База данных недоступна",
            }
        ]

    """

    @staticmethod
    def to_json_success(data):
        result_list = []
        for n in data:
            response_sample = {
                                "id": n[0],
                                "code": n[1],
                                "name": n[2],
                                "sign": n[3]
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

