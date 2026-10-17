class Settings:
    def __init__(self, twelve_hour=False):
        self.twelve_hour = twelve_hour

    def change_time_format(self, format):
        if format == 12:
            self.twelve_hour = True
        elif format == 24:
            self.twelve_hour = False
