from datetime import datetime


def generate_log(data):
    """Write each entry of data on its own line in log_YYYYMMDD.txt and return the filename."""
    # A string is iterable too, so check for a real list before writing anything
    if not isinstance(data, list):
        raise ValueError("Log data must be a list of entries.")

    filename = f"log_{datetime.now().strftime('%Y%m%d')}.txt"

    with open(filename, "w") as file:
        for entry in data:
            file.write(f"{entry}\n")

    print(f"Log written to {filename}")
    return filename


if __name__ == "__main__":
    generate_log(["User logged in", "User updated profile", "Report exported"])
