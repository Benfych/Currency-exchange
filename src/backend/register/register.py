class Register:
    """
    Патерн регистра, создан для удобнвого добавления model/view
    и получения их из handler


    """

    _instance = None

    def __new__(cls, *args, **kwargs):
        if cls._instance is None:
            cls._instance = super().__init__(cls)

        return cls._instance

    def __init__(self):
        self.models = {}
        self.views = {}

    def add_model(self, model_name, model_class, DAO):
        """

        :param model_name:
        :param model_class:
        :param DAO:
        :return:
        """

        # self.models[mo]



    def add_view(self):
        pass







