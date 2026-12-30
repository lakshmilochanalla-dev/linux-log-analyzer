

def show_latest_logs(filename, number=5):

    log_entries = []

    with open(filename, "r") as file:

        for line in file:

            log_entries.append(line.strip())

    print("\n========== LATEST LOG ENTRIES ==========")

    latest_entries = log_entries[-number:]

    for entry in latest_entries:

        print(entry)

    print("========================================")


def count_log_levels(filename):

    info_count = 0
    warning_count = 0
    error_count = 0
    critical_count = 0
    total_logs = 0

    with open(filename, "r") as file:

        for line in file:

            total_logs += 1

            if "INFO" in line:
                info_count += 1

            elif "WARNING" in line:
                warning_count += 1

            elif "ERROR" in line:
                error_count += 1

            elif "CRITICAL" in line:
                critical_count += 1

    return total_logs, info_count, warning_count, error_count, critical_count



def find_frequent_errors(filename):

    error_messages = {}

    with open(filename, "r") as file:

        for line in file:

            if "ERROR" in line:

                message = line.strip().split("ERROR", 1)[1].strip()

                if message in error_messages:
                    error_messages[message] += 1

                else:
                    error_messages[message] = 1

    return error_messages
