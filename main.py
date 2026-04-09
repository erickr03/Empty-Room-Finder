import pandas as pd


def main():
    df = pd.read_csv("Course_Schedule_202610_CS_2026319_14814.csv")
    df= df.drop(columns=["Comments", "Info", "Credits"])
    print(df.head())


if __name__ == "__main__":
    main()