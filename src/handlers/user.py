class User:

    def __init__(self, name_utf8: str, pswd_hash: str, id: int, admin: bool) -> None:
        self.name_utf8 = name_utf8
        self.pswd_hash = pswd_hash
        self.id = id
        self.admin = admin

        self.__create_data_folder()

    def __create_data_folder(self) -> None:
        pass