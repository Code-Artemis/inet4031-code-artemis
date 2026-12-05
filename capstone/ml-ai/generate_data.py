import csv
import random
from pathlib import Path

# Fixed random seed for reproducibility
random.seed(42)

# Number of tickets to generate
NUM_TICKETS = 5000

# Ticket categories and possible issues
categories = {
    "Printers": [
        "Printer is jammed",
        "Shipping labels will not print",
        "Printer is offline",
        "Label printer has an error",
        "Printing service is unavailable"
    ],
    "Access": [
        "Employee cannot log in",
        "Password reset is not working",
        "User account is locked",
        "Authentication is failing",
        "Access permission is denied"
    ],
    "Network": [
        "Wi-Fi connection is unstable",
        "Internet connection is unavailable",
        "Network connection keeps dropping",
        "Router is not responding",
        "Network service is experiencing errors"
    ],
    "Scanners": [
        "Handheld scanner is not syncing",
        "Barcode reader is not responding",
        "Scanner cannot read labels",
        "Scanning device is disconnected",
        "Barcode scanning is failing"
    ],
    "Applications": [
        "Dispatch application is frozen",
        "Inventory software is not responding",
        "Application is displaying errors",
        "Tracking system is unavailable",
        "Software is crashing"
    ]
}

# Severity levels and descriptions of their impact
severities = {
    "Low": [
        "but work can continue",
        "with minimal disruption",
        "and a workaround is available",
        "causing a minor inconvenience"
    ],
    "Medium": [
        "affecting several employees",
        "causing operational delays",
        "disrupting one department",
        "reducing productivity"
    ],
    "High": [
        "preventing all operations",
        "affecting every warehouse",
        "causing a major business outage",
        "stopping critical operations"
    ]
}

# Save the dataset in the same folder as this script
output_file = Path(__file__).parent / "dataset.csv"

# Generate synthetic support tickets
with open(output_file, "w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow(["title", "category", "severity"])

    for i in range(NUM_TICKETS):
        category = random.choice(list(categories))
        severity = random.choice(list(severities))

        issue = random.choice(categories[category])
        impact = random.choice(severities[severity])
        depot = random.randint(1, 100)

        title = f"{issue} at Depot {depot}, {impact}"

        # Add a small amount of label noise
        if random.random() < 0.03:
            severity = random.choice([
                level for level in severities
                if level != severity
            ])

        writer.writerow([title, category, severity])

print(f"Successfully generated {NUM_TICKETS} tickets.")
print(f"Dataset saved to: {output_file}")
