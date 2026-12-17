from datetime import datetime


class HistoryManager:

    def __init__(self):
        self.records = []

    def add(self, expression, result):
        record = {
            "expression": expression,
            "result": result,
            "time": datetime.now().strftime("%H:%M:%S")
        }
        self.records.append(record)

    def get_history(self):
        return list(reversed(self.records))

    def clear_history(self):
        self.records.clear()

    def get_count(self):
        return len(self.records)
