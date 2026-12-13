from pathlib import Path
from datetime import date as Date

DATA_FILE = Path(__file__).parent / "data_weather.txt"
MONTHS = ["Январь", "Февраль", "Март", "Апрель", "Май", "Июнь",
          "Июль", "Август", "Сентябрь", "Октябрь", "Ноябрь", "Декабрь"]


def temperature_growth(path: Path) -> dict[int, int]:
    previous_temperature = None
    previous_month = None
    growth_days = {}
    with open(path, encoding="utf-8") as file:
        for line in file:
            _, date, temperature = line.split()
            current_temperature = int(temperature)
            current_month = Date.fromisoformat(date).month
            if current_month == previous_month and current_temperature > previous_temperature:
                    growth_days[current_month] = growth_days.get(current_month, 0) + 1
            previous_month = current_month
            previous_temperature = current_temperature
    return growth_days


if __name__ == "__main__":
    expected = [13, 11, 16, 15, 16, 14, 14, 14, 15, 12, 13, 16]

    result = temperature_growth(DATA_FILE)
    print(f"Файл: {DATA_FILE.name}")
    for month in range(1, 13):
        days = result.get(month, 0)
        status = "OK" if days == expected[month - 1] else "ОШИБКА"
        print(f"{MONTHS[month - 1]}: {days} (ожидалось {expected[month - 1]}) {status}")
