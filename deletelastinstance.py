import boto3

# ---------- CONFIG ----------
REGION = "us-east-1"

# ---------- CONNECT ----------
ec2 = boto3.resource("ec2", region_name=REGION)

# ---------- GET ALL INSTANCES ----------
instances = list(ec2.instances.all())

if not instances:
    print("No instances found.")
    exit()

# ---------- SORT BY LAUNCH TIME ----------
latest_instance = sorted(
    instances,
    key=lambda x: x.launch_time,
    reverse=True
)[0]

# ---------- INFO ----------
print(f"Latest Instance ID: {latest_instance.id}")
print(f"Launch Time: {latest_instance.launch_time}")
print(f"State: {latest_instance.state['Name']}")

# ---------- CONFIRM ----------
confirm = input("Do you want to terminate this instance? (yes/no): ")

if confirm.lower() != "yes":
    print("Cancelled.")
    exit()

# ---------- TERMINATE ----------
print("Terminating instance...")
latest_instance.terminate()

print("Waiting for termination...")
latest_instance.wait_until_terminated()

print(f"Instance {latest_instance.id} terminated successfully.")