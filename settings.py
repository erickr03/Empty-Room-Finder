from pathlib import Path
import json
class Settings:
    def __init__(self, twelve_hour=False):
        self.twelve_hour = twelve_hour

    def change_time_format(self, format):
        if format == 12:
            self.twelve_hour = True
        elif format == 24:
            self.twelve_hour = False

    def create_settings_json(self):

        file_path = Path("settings.json")

        if not file_path.is_file():
            data={
                "12-hour" : False,
                "csv_file_names":
                {
                    "full_sem_clean_csv" : "2026_Fall.csv",
                    "full_rooms_csv": "full_rooms.csv"
                }
                }
            with open("settings.json","w", encoding="utf-8") as file:
                json.dump(data,file,indent=4)


my_settings = Settings()

my_settings.create_settings_json()