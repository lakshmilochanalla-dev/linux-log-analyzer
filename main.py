
from log_analyzer import show_latest_logs, count_log_levels, find_frequent_errors
from report_generator import generate_report, save_report

# Display latest log entries
show_latest_logs("sample.log", 5)

# Count log levels
total, info, warning, error, critical = count_log_levels("sample.log")

# Find frequent errors
frequent_errors = find_frequent_errors("sample.log")

# Generate report
result = generate_report(total, info, warning, error, critical, frequent_errors)

# Save report
save_report(result)

