from http.server import BaseHTTPRequestHandler
from ..exceptions import CurrencyCodeMissing,AppException, CurrenciesCodeMissing, FormFieldMissing
from urllib.parse import parse_qs
from ..utils import Registry
import re

class Handler(BaseHTTPRequestHandler):
    """
    Контроллер принимающий и реагирующий на HTTP-запросы

    Орудует:
        - model_data: содержит полезную нагрузку успешного запроса, получает из модели
        - error_data: содержит полезную нагрузку ответа с ошибкой, получает из объекта ошибки
    """

    def __init__(self, request, client_address, server):
        self._registry = Registry
        self._url_regex = {
            "/currencies": r"\B/currencies",
            "/currencies/": r"\B/currencies/([A-Z]{3}|)",
            "/exchangeRates": r"\B/exchangeRates",
            "/exchangeRates/": r"\B/exchangeRates/([A-Z]{6}|)",
            "/exchangeRate/": r"\B/exchangeRate/([A-Z]{6}|)",
            "/exchange_currencie/": r"\B/exchange\?from=([A-Z]{3})&to=([A-Z]{3})&amount=([0-9]{1,100})",
        }

        super().__init__(request, client_address, server)

    def do_GET(self):
        if not (re.fullmatch(self._url_regex["/currencies"], self.path) is None):
            currencies_model = self._registry.get_model("CurrenciesModel")
            currencies_view = self._registry.get_view("CurrenciesView")
            try:
                model_data, response_code = currencies_model.get_all_currencies(), 200

            except AppException as error_object:
                error_data, response_code = error_object.get_error_data(), error_object.response_code

            if response_code == 200:
                view_data = currencies_view.to_json_success(model_data)
                self.build_and_send_http_response(response_code, view_data)

            elif response_code != 200:
                view_data = currencies_view.to_json_error(error_data)
                self.build_and_send_http_response(response_code, view_data)


        if not (re.fullmatch(self._url_regex["/currencies/"], self.path) is None):
            currencies_model = self._registry.get_model("CurrenciesModel")
            currencies_view = self._registry.get_view("CurrenciesView")
            currency_code = self.path.split("/")[-1]
            try:
                if len(self.path.split("/")[-1]) == 0:
                    raise CurrencyCodeMissing

                model_data, response_code = currencies_model.get_currency_by_code(currency_code), 200

            except AppException as error_object:
                error_data, response_code = error_object.get_error_data(), error_object.response_code

            if response_code == 200:
                view_data = currencies_view.to_json_success(model_data)
                self.build_and_send_http_response(response_code, view_data)

            elif response_code != 200:
                view_data = currencies_view.to_json_error(error_data)
                self.build_and_send_http_response(response_code, view_data)


        if not (re.fullmatch(self._url_regex["/exchangeRates"], self.path) is None):
            exchange_rates_model = self._registry.get_model("ExchangeRatesModel")
            exchange_rates_view = self._registry.get_view("ExchangeRatesView")

            try:
                model_data, response_code = exchange_rates_model.get_all_exchange_rates(), 200

            except AppException as error_object:
                error_data, response_code = error_object.get_error_data(), error_object.response_code

            if response_code == 200:
                view_data = exchange_rates_view.to_json_success(model_data)
                self.build_and_send_http_response(response_code, view_data)

            elif response_code != 200:
                view_data = exchange_rates_view.to_json_error(error_data)
                self.build_and_send_http_response(response_code, view_data)


        if not (re.fullmatch(self._url_regex["/exchangeRates/"], self.path) is None):
            exchange_rates_model = self._registry.get_model("ExchangeCurrencyModel")
            exchange_rates_view = self._registry.get_view("ExchangeCurrencyView")
            try:
                if len(self.path.split("/")[-1]) < 6:
                    raise CurrenciesCodeMissing
                base_cur_code = self.path.split("/")[2][:3]
                target_cur_code = self.path.split("/")[2][3:6]
                model_data, response_code = exchange_rates_model.get_exchange_rate_by_code(base_cur_code,
                                                                                           target_cur_code), 200
            except AppException as error_object:
                error_data, response_code = error_object.get_error_data(), error_object.response_code

            if response_code == 200:
                view_data = exchange_rates_view.to_json_success(model_data)
                self.build_and_send_http_response(response_code, view_data)

            elif response_code != 200:
                view_data =exchange_rates_view.to_json_error(error_data)
                self.build_and_send_http_response(response_code, view_data)


        if not (re.fullmatch(self._url_regex["/exchangeRates/"], self.path) is None):
            exchange_rates_model = self._registry.get_model("ExchangeRatesModel")
            exchange_rates_view = self._registry.get_view("ExchangeRatesView")
            try:
                if len(self.path.split("/")[-1]) < 6:
                    raise CurrenciesCodeMissing
                base_cur_code = self.path.split("/")[2][:3]
                target_cur_code = self.path.split("/")[2][3:6]
                model_data, response_code = exchange_rates_model.get_exchange_rate_by_code(base_cur_code,
                                                                                           target_cur_code), 200
            except AppException as error_object:
                error_data, response_code = error_object.get_error_data(), error_object.response_code

            if response_code == 200:
                view_data = exchange_rates_view.to_json_success(model_data)
                self.build_and_send_http_response(response_code, view_data)

            elif response_code != 200:
                view_data =exchange_rates_view.to_json_error(error_data)
                self.build_and_send_http_response(response_code, view_data)

        if not (re.fullmatch(self._url_regex["/exchange_currencie/"], self.path) is None):
            exchange_currency_model = self._registry.get_model("ExchangeCurrencyModel")
            exchange_currency_view = self._registry.get_view("ExchangeCurrencyView")
            base_cur_code, target_cur_code, amount = re.match(self._url_regex["/exchange_currencie/"],
                                                              self.path).groups()
            try:
                model_data, response_code = exchange_currency_model.get_exchange_currency(base_cur_code,
                                                                                       target_cur_code,
                                                                                       amount), 200

            except AppException as error_object:
                error_data, response_code = error_object.get_error_data(), error_object.response_code

            if response_code == 200:
                view_data = exchange_currency_view.to_json_success(model_data)
                self.build_and_send_http_response(response_code, view_data)

            elif response_code != 200:
                view_data = exchange_currency_view.to_json_error(error_data)
                self.build_and_send_http_response(response_code, view_data)


    def do_POST(self):
        if not (re.fullmatch(self._url_regex["/exchangeRates"], self.path) is None):
            exchange_rates_model = self._registry.get_model("ExchangeRatesModel")
            exchange_rates_view = self._registry.get_view("ExchangeRatesView")
            content_length = int(self.headers["Content-Length"])
            post_data = parse_qs(self.rfile.read(content_length).decode("UTF-8"))
            try:
                if len(self.path.split("/")[-1]) < 6:
                    raise CurrenciesCodeMissing
                if len(post_data) != 3 or (post_data["baseCurrencyCode"][0] == post_data["targetCurrencyCode"][0]):
                    raise FormFieldMissing
                base_cur_code = post_data["baseCurrencyCode"][0]
                target_cur_code = post_data["targetCurrencyCode"][0]
                rate = post_data["rate"][0]
                model_data, response_code = exchange_rates_model.add_exchange_rate(base_cur_code,
                                                                                   target_cur_code,
                                                                                   rate), 200
            except AppException as error_object:
                error_data, response_code = error_object.get_error_data(), error_object.response_code

            if response_code == 200:
                print(model_data)
                view_data = exchange_rates_view.to_json_success(model_data)
                self.build_and_send_http_response(response_code, view_data)

            elif response_code != 200:
                view_data = exchange_rates_view.to_json_error(error_data)
                self.build_and_send_http_response(response_code, view_data)


        if not (re.fullmatch(self._url_regex["/currencies"], self.path) is None):
            currencies_model = self._registry.get_model("CurrenciesModel")
            currencies_view = self._registry.get_view("CurrenciesView")
            content_length = int(self.headers["Content-Length"])
            post_data = parse_qs(self.rfile.read(content_length).decode("UTF-8"))
            try:
                if ("name" and "code" and "sign" not in post_data) and len(post_data) != 3:
                    raise FormFieldMissing
                code = post_data["code"][0]
                name = post_data["name"][0]
                sign = post_data["sign"][0]
                model_data, response_code = currencies_model.add_new_currency(code, name, sign), 200

            except AppException as error_object:
                error_data, response_code = error_object.get_error_data(), error_object.response_code

            if response_code == 200:
                view_data = currencies_view.to_json_success(model_data)
                self.build_and_send_http_response(response_code, view_data)

            elif response_code != 200:
                view_data = currencies_view.to_json_error(error_data)
                self.build_and_send_http_response(response_code, view_data)


    def do_PATCH(self):
        if not (re.fullmatch(self._url_regex["/exchangeRate/"], self.path) is None):
            exchange_rates_model = self._registry.get_model("ExchangeRatesModel")
            exchange_rates_view = self._registry.get_view("ExchangeRatesView")
            content_length = int(self.headers["Content-Length"])
            post_data = parse_qs(self.rfile.read(content_length).decode("UTF-8"))
            try:
                if len(self.path.split("/")[-1]) < 6:
                    raise CurrenciesCodeMissing
                if ("rate" not in post_data) and (len(post_data) != 1):
                    raise FormFieldMissing
                new_rate = round(float(post_data["rate"][0]), 6)
                if new_rate:
                    base_cur_code = self.path.split("/")[2][:3]
                    target_cur_code = self.path.split("/")[2][3:6]
                    model_data, response_code = exchange_rates_model.change_exchange_rate(base_cur_code,
                                                                                          target_cur_code,
                                                                                          new_rate), 200
            except AppException as error_object:
                error_data, response_code = error_object.get_error_data(), error_object.response_code

            if response_code == 200:
                view_data = exchange_rates_view.to_json_success(model_data)
                self.build_and_send_http_response(response_code, view_data)

            elif response_code != 200:
                view_data = exchange_rates_view.to_json_error(error_data)
                self.build_and_send_http_response(response_code, view_data)


    def build_and_send_http_response(self, response_code, view_data):
        self.send_response(response_code)
        self.send_header("Content-type", "application/json; charset=utf-8")
        self.end_headers()
        self.wfile.write(view_data.encode("UTF-8"))

