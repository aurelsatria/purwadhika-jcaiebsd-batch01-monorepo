# Soal 3 (Bonus Challenge) - Log Analyzer
# Baca instruksi lengkap di README.md pada folder ini.

# Daftar level log yang dianggap valid (didefinisikan di level global).
VALID_LEVELS = ("INFO", "WARNING", "ERROR")


def parse_line(line):
    """
    Pecah satu baris log menjadi (timestamp, level, message).
    Kembalikan None jika baris tidak valid.
    """
    # TODO
    parsed_line = tuple(item.strip() for item in line.split("|", 2))

    if (line.count("|") < 2) or (parsed_line[1] not in VALID_LEVELS):
        return None

    return parsed_line


def analyze_log(log_path):
    """
    Baca file log dan kembalikan dictionary ringkasan.
    Kembalikan None jika file tidak ditemukan.
    """
    # TODO
    dict_output = {
        "total": 0,
        "levels": {},
        "first_error": (),
        "malformed": 0
    }

    levels = {
        "INFO": 0,
        "WARNING": 0,
        "ERROR": 0
    }

    try:
        with open(log_path, "r") as file:
            contents = file.read().split("\n")
            for item in contents:
                if item:
                    parsed_line = parse_line(item)
                    if parsed_line:
                        dict_output["total"] += 1
                        levels[parsed_line[1]] += 1
                        if parsed_line[1] == "ERROR" and not dict_output["first_error"]:
                            dict_output["first_error"] = (parsed_line[0], parsed_line[2])
                    else:
                        dict_output["malformed"] += 1
                                
        dict_output["levels"] = levels
        return dict_output
    except FileNotFoundError:
        return None


def write_report(result, report_path):
    """
    Tulis ringkasan (hasil analyze_log) ke file teks laporan.
    """
    # TODO
    print(result)
    if result["first_error"]:
        content_first_error = f'{result["first_error"][0]} | {result["first_error"][1]}'
    else:
        content_first_error = "none"

    text_report = f'''\
LOG REPORT
total lines   : {result["total"]}
INFO          : {result["levels"]["INFO"]}
WARNING       : {result["levels"]["WARNING"]}
ERROR         : {result["levels"]["ERROR"]}
malformed     : {result["malformed"]}
first error   : {content_first_error}'''

    with open(report_path, "w") as file:
        file.write(text_report)

    # text_report = (
    #     'LOG REPORT\n'
    #     f'total lines   : {result["total"]}\n'
    #     f'INFO          : {result["levels"]["INFO"]}\n'
    #     f'WARNING       : {result["levels"]["WARNING"]}\n'
    #     f'ERROR         : {result["levels"]["ERROR"]}\n'
    #     f'malformed     : {result["malformed"]}\n'
    #     f'first error   : {content_first_error}'
    # )


if __name__ == "__main__":
    result = analyze_log("sample.log")
    if result is None:
        print("File log tidak ditemukan")
    else:
        write_report(result, "report.txt")
        print("Laporan ditulis ke report.txt")
