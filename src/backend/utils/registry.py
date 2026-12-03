class Registry:
    """
    Патерн регистра, создан для удобнвого добавления model/view
    и получения их из handler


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
        :param view_name:
        :param view_class:
        :return:
        """

        cls._views[view_name] = {
            "view_class": view_class
        }

    @classmethod
    def get_model(cls, model_name):
        return cls._models[model_name]["model_class"](cls.models["dao_class"]())

    @classmethod
    def get_view(cls, view_name):
        return cls._views[view_name]["view_name"]
