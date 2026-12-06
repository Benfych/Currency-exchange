class Registry:
    """
    Патерн регистра, создан для удобного добавления model/views
    и получения их в handler

    """

    _models = {}
    _views = {}

    @classmethod
    def add_model(cls, model_name, model_class, dao_class, dao_config):
        """
        Добавлеие модели в регистр
        :param model_name: имя модели
        :param model_class: класс модели
        :param dao_class: класс dao
        :param dao_config: конфигурация dao
        :return:
        """

        cls._models[model_name] = {
            "model_class": model_class,
            "dao_class": dao_class,
            "dao_config": dao_config
        }

    @classmethod
    def add_view(cls, view_name, view_class):
        """
        Добавление view в регистр
        :param view_name:
        :param view_class:
        """

        cls._views[view_name] = {
            "view_class": view_class
        }

    @classmethod
    def get_model(cls, model_name):
        """
        Получения model из регистра

        :param model_name: имя требуемой model
        :return model(dao): экземпляр выбранной model с прброшенным DAO
        """
        return cls._models[model_name]["model_class"](
            cls._models[model_name]["dao_class"](cls._models[model_name]["dao_config"]))

    @classmethod
    def get_view(cls, view_name):
        return cls._views[view_name]["view_class"]
