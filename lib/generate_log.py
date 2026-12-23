from datetime import datetime


def generate_log(log_data):
    """Write each entry in log_data to a timestamped log file and return its name."""
    # Only lists are accepted
    if not isinstance(log_data, list):
        raise ValueError("log_data must be a list")

    # Filename follows the pattern log_YYYYMMDD.txt
    filename = f"log_{datetime.now().strftime('%Y%m%d')}.txt"

    # Write one entry per line (an empty list creates an empty file)
    with open(filename, "w") as file:
        for entry in log_data:
            file.write(f"{entry}\n")

    print(f"Log written to {filename}")
    return filename


if __name__ == "__main__":
    log_data = ["User logged in", "User updated profile", "Report exported"]
    generate_log(log_data)