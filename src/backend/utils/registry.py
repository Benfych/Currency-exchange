class Registry:
    """
    Патерн регистра, создан для удобнвого добавления model/views
    и получения их в handler


    """

    _models = {}
    _views = {}

    @classmethod
    def add_model(cls, model_name, model_class, dao_class):
        """
        Добавлеие модели в регистр
        :param model_name:
        :param model_class:
        :param dao_class:
        :return:
        """

        cls._models[model_name] = {
            "model_class": model_class,
            "dao_class": dao_class,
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
        return cls._models[model_name]["model_class"](cls._models[model_name]["dao_class"])

    @classmethod
    def get_view(cls, view_name):
        return cls._views[view_name]["view_class"]
