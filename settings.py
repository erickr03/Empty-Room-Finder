from pathlib import Path
import json
import datetime
class Settings:
    def __init__(self, twelve_hour=False):
        self.twelve_hour = twelve_hour
        self.current_semester = None
        self.sem_clean_classes = None
        self.sem_rooms = None

    def change_time_format(self, format):
        if format == 12:
            self.twelve_hour = True
        elif format == 24:
            self.twelve_hour = False
        self.update_settings_file()

    # Default argument none will create default settings, an argument being passed -> updating settings
    def write_settings_json(self,data=None):
        # this function will only be called by self.load_settings_json()
        file_path = Path("settings.json")

        if not file_path.is_file():
            semester = self.find_current_semester()
            clean_filename = semester.replace(" ", "_")+ "_Clean.csv"
            data={
                "12-hour" : False,
                "csv_file_names":
                {
                    "full_sem_clean_csv" : clean_filename,
                    "full_rooms_csv": "full_rooms.csv"
                },
                "semester": semester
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
                self.current_semester = json_data["semester"]
            except FileNotFoundError:
                print("The settings file does not exist, creating a new settings file")
                self.write_settings_json()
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
        # update the json file if user changes settings

        with open("settings.json", 'r') as json_file:
            data = json.load(json_file)
        data["12-hour"] = self.twelve_hour
        data["csv_file_names"]["full_sem_clean_csv"] = self.sem_clean_classes
        data["csv_file_names"]["full_rooms_csv"] = self.sem_rooms
        data["semester"] = self.current_semester

        self.write_settings_json(data)
    def find_current_semester(self):
        
        date = datetime.datetime.now()
        month = date.month
        year = date.year
        
        if month in range(1,6):
            term = "Spring"
        elif month in range(9,13):
            term = "Fall"
        else:
            pass
        return (f"{year} {term}")
    def get_clean_filename(self):
        return self.sem_clean_classes
    def get_rooms_filename(self):
        return self.sem_rooms



def test_settings():
    my_settings = Settings()

    my_settings.load_settings_json()

    print(my_settings.sem_clean_classes)
    print(my_settings.sem_rooms)
    current = my_settings.find_current_semester()
    print(current)
