class MemoryService:

    last_table = None

    @classmethod
    def save_table(cls, table):
        cls.last_table = table

    @classmethod
    def get_last_table(cls):
        return cls.last_table