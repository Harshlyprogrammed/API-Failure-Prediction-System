import random
import csv

random.seed(42)

headers = [
    "response_time",
    "cpu",
    "memory",
    "rpm",
    "error_rate",
    "label"
]

def generate_api_log():
    rpm = random.randint(50, 1500)

    # CPU usage depends on incoming traffic
    cpu = rpm / 15 + random.randint(-5, 5)

    # Keep CPU within 10% to 100%
    cpu = max(10, min(round(cpu), 100))

    # Memory usage depends on CPU usage
    memory = cpu + random.randint(-10, 10)

    # Keep Memory within 20% to 100%
    memory = max(20, min(memory, 100))

    # Response time increases with CPU usage
    response_time = 100 + (cpu * 18) + random.randint(-100, 100)

    # Ensure minimum response time is 50 ms
    response_time = max(50, response_time)

    # Error rate increases when CPU usage becomes high
    if cpu < 60:
        error_rate = round(random.uniform(0.00, 0.05), 2)
    elif cpu < 80:
        error_rate = round(random.uniform(0.05, 0.15), 2)
    else:
        error_rate = round(random.uniform(0.15, 0.50), 2)

    # Calculate failure score
    failure_score = 0

    if response_time > 1800:
        failure_score += 1

    if cpu > 85:
        failure_score += 1

    if memory > 85:
        failure_score += 1

    if error_rate > 0.20:
        failure_score += 1

    if rpm > 1200:
        failure_score += 1    

    if failure_score >= 3:
        label = 1
    else:
        label = 0

    return [
        response_time,
        cpu,
        memory,
        rpm,
        error_rate,
        label
    ]

# Open CSV file for writing
with open("api_logs.csv", "w", newline="") as file:
        writer = csv.writer(file)

        writer.writerow(headers)

        for i in range(5000):
            writer.writerow(generate_api_log())

print("Dataset generated successfully!")