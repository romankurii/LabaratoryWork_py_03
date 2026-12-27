import csv
import json
import configparser
import stats_utils as su

# TODO: словник порогових значень
# для визначення різких перепадів

thresholds = {
    "temperature": 7,
    "humidity": 20,
    "pressure": 5000
}

def read_csv(filename):
    """Зчитує дані з CSV і повертає словник з показниками."""

    # TODO: зчитування CSV та формування словника

    data = {
        "temperature": {},
        "humidity": {},
        "pressure": {}
    }

    # Відкриття файлу для читання
    with open(filename, "r", encoding="utf-8") as file:

        # Зчитування рядків CSV у вигляді словників
        reader = csv.DictReader(file)

        # Перебір записів вимірювань
        for row in reader:
            timestamp = row["timestamp"]

            data["temperature"][timestamp] = float(row["temperature"])
            data["humidity"][timestamp] = float(row["humidity"])
            data["pressure"][timestamp] = int(row["pressure"])

    return data



def read_config(filename):
    """Зчитує файл конфігурації INI."""

    # TODO: зчитування налаштувань
    # та формування словника характеристик

    config = configparser.ConfigParser()

    # Зчитування файлу налаштувань
    with open(filename, "r", encoding="utf-8") as file:
        config.read_file(file)

    settings = {}

    # Перебір розділів конфігурації
    for section in config.sections():
        stats = config[section]["stats"]

        # Формування списку характеристик
        settings[section] = []

        for stat in stats.split(","):
            settings[section].append(stat.strip())

    return settings



def main():
    
    try:
        # 1. Зчитування даних
        # TODO: отримання словника з показами
        data = read_csv("data.csv")
        

        # 2. Зчитування налаштувань
        # TODO: отримання словника характеристик
        settings = read_config("config.ini")
        

    except FileNotFoundError:
        print("Помилка: файл не знайдено!")
        return

    except (ValueError, KeyError, configparser.Error):
        print("Помилка: неправильний формат даних!")
        return


        # 3. Обробка кожного параметра
    # TODO: виведення таблиць та обчислення характеристик

    results = {}

    for parameter in settings:

        # Отримання словника вимірювань
        data_dict = data[parameter]

        # Виведення таблиці показників
        su.print_table(parameter, data_dict)

        # Отримання списків значень та міток часу
        values = list(data_dict.values())
        timestamps = list(data_dict.keys())

        # Створення словника результатів для показника
        results[parameter] = {}

        # Обчислення характеристик згідно з config.ini
        for stat in settings[parameter]:

            if stat == "average":
                results[parameter][stat] = su.get_average(values)

            elif stat == "min":
                results[parameter][stat] = su.get_min(values)

            elif stat == "max":
                results[parameter][stat] = su.get_max(values)

            elif stat == "median":
                results[parameter][stat] = su.get_median(values)

            elif stat == "jumps":
                results[parameter][stat] = su.detect_jumps(
                    values, timestamps, thresholds[parameter]
                )


    # 4. Збереження результатів у JSON
    # TODO: збереження результатів розрахунків у файл

    with open("results.json", "w", encoding="utf-8") as file:
        json.dump(results, file, ensure_ascii=False, indent=4)


if __name__ == "__main__":
    main()