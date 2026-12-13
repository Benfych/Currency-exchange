class Registry:
    """
    Патерн регистра, создан для удобного добавления model/views
    и получения их в handler

    """
    _models = {}
    _views = {}
    _dao = {}

    @classmethod
    def add_model(cls, model_class):
        """
        Добавлеие модели в регистр
        :param model_class: класс модели
        :param dao_config: конфигурация dao
        :return:
        """

        cls._models[model_class.__name__] = {
            "model_class": model_class,
        }


    @classmethod
    def add_dao(cls, dao_class, dao_config):
        """
        :param dao_class:
        :param dao_config:
        :return:
        """

        cls._dao[dao_class.__name__] = {
            "dao_class": dao_class,
            "dao_config": dao_config,
        }

    @classmethod
    def add_view(cls, view_class):
        """
        Добавление view в регистр
        :param view_class:
        """

        cls._views[view_class.__name__] = {
            "view_class": view_class
        }

    @classmethod
    def get_model(cls, model_name):
        """
        Получения model из регистра

        :param model_name: имя требуемой model
        :return model(dao): экземпляр выбранной model с прброшенным DAO
        """
        return cls._models[model_name]["model_class"]()

    @classmethod
    def get_view(cls, view_name):
        return cls._views[view_name]["view_class"]()

    @classmethod
    def get_dao(cls, dao_name):
        return cls._dao[dao_name]["dao_class"](cls._dao[dao_name]["dao_config"])