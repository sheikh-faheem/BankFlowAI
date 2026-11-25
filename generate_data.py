
import random
import uuid
from datetime import date, datetime, timedelta
from decimal import Decimal

from google.cloud import bigquery

PROJECT_ID = "arcane-indexer-466106-h1"
DATASET_ID = "bankflow_db"

client = bigquery.Client(project=PROJECT_ID)
random.seed(42)

# Fictional customer data
first_names = [
    "Aarav", "Vivaan", "Aditya", "Arjun", "Reyansh",
    "Ishaan", "Kabir", "Rohan", "Ananya", "Diya",
    "Aadhya", "Saanvi", "Meera", "Ira", "Priya"
]

last_names = [
    "Sharma", "Patel", "Kumar", "Reddy", "Verma",
    "Nair", "Shetty", "Gupta", "Mehta", "Rao"
]

cities = [
    ("Bengaluru", "Karnataka"),
    ("Mysuru", "Karnataka"),
    ("Mumbai", "Maharashtra"),
    ("Pune", "Maharashtra"),
    ("Hyderabad", "Telangana"),
    ("Chennai", "Tamil Nadu"),
    ("Kochi", "Kerala"),
    ("Delhi", "Delhi")
]

occupations = [
    "Software Engineer",
    "Teacher",
    "Business Owner",
    "Doctor",
    "Accountant",
    "Government Employee",
    "Marketing Executive",
    "Freelancer"
]

customers = []

for i in range(100):
    first = random.choice(first_names)
    last = random.choice(last_names)
    city, state = random.choice(cities)

    customer = {
        "customer_id": str(uuid.uuid4()),
        "first_name": first,
        "last_name": last,
        "email": f"customer{i+1}@example.com",
        "phone": f"90000{i+1:05d}",
        "date_of_birth": date(
            random.randint(1970, 2002),
            random.randint(1, 12),
            random.randint(1, 28)
        ).isoformat(),
        "city": city,
        "state": state,
        "occupation": random.choice(occupations),
        "annual_income": str(
            Decimal(random.randint(250000, 2000000))
        ),
        "customer_since": (
            date.today() - timedelta(days=random.randint(100, 2500))
        ).isoformat(),
        "kyc_status": random.choice(
            ["VERIFIED", "PENDING", "REJECTED"]
        ),
        "created_at": datetime.utcnow().isoformat()
    }

    customers.append(customer)

# Upload customers using a BigQuery load job
table_id = f"{PROJECT_ID}.{DATASET_ID}.customers"

job_config = bigquery.LoadJobConfig(
    write_disposition="WRITE_APPEND"
)

job = client.load_table_from_json(
    customers,
    table_id,
    job_config=job_config
)

job.result()

print(f"Successfully uploaded {len(customers)} customers!")
print("Customer generation completed.")
