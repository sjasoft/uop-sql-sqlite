from uop.sql.base import table as base

class Table(base.Table):
    def named_parameter(self, name):
        return f":{name}"
    