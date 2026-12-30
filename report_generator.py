
def generate_report(total_logs, info_count, warning_count, error_count, critical_count, frequent_errors):

    report = "========== LOG ANALYSIS REPORT ==========\n"

    report += f"Total Log Entries: {total_logs}\n"

    report += "\nLog Level Summary:\n"

    report += f"INFO: {info_count}\n"
    report += f"WARNING: {warning_count}\n"
    report += f"ERROR: {error_count}\n"
    report += f"CRITICAL: {critical_count}\n"

    report += "\nFrequent Errors:\n"

    for message, count in frequent_errors.items():
        report += f"{message}: {count}\n"
    report += "=========================================\n"

    return report

def save_report(report, filename="report.txt"):

    with open(filename, "w") as file:
        file.write(report)

    print("Report saved successfully!")
