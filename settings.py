from pathlib import Path
import json
class Settings:
    def __init__(self, twelve_hour=False):
        self.twelve_hour = twelve_hour
        self.sem_clean_classes = None
        self.sem_rooms = None

    def change_time_format(self, format):
        if format == 12:
            self.twelve_hour = True
        elif format == 24:
            self.twelve_hour = False
        self.update_settings_file()

    def create_settings_json(self,data):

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
        with open(file_path,"w", encoding="utf-8") as file:
            json.dump(data,file,indent=4)

    def load_settings_json(self):
        json_data = None
        while True:
            try:
                with open("settings.json", 'r') as json_file:
                    json_data = json.load(json_file)
                self.twelve_hour = json_data["12-hour"]
                self.sem_clean_classes = json_data["csv_file_names"]["full_sem_clean_csv"]
                self.sem_rooms = json_data["csv_file_names"]["full_rooms_csv"]
            except FileNotFoundError:
                print("The settings file does not exist, creating a new settings file")
                self.create_settings_json()
            except Exception as e:
                print(f"Error occured: {e}")
            else:
                break
        return json_data

    def is_time_format_12(self):
        if self.twelve_hour == None:
            self.twelve_hour == False
        return self.twelve_hour
    
    def update_settings_file(self):
        with open("settings.json", 'r') as json_file:
            data = json.load(json_file)
        data["12-hour"] = self.twelve_hour
        data["csv_file_names"]["full_sem_clean_csv"] = self.sem_clean_classes
        data["csv_file_names"]["full_rooms_csv"] = self.sem_rooms

        self.create_settings_json(data)


def test_settings():
    my_settings = Settings()

    my_settings.load_settings_json()

    print(my_settings.sem_clean_classes)
    print(my_settings.sem_rooms)

test_settings()