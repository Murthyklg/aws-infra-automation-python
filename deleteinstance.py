import boto3

# ---------- CONFIG ----------
REGION = "us-east-1"

# ---------- INPUT ----------
instance_id = input("Enter EC2 Instance ID to delete: ").strip()

# ---------- CONNECT ----------
ec2 = boto3.resource("ec2", region_name=REGION)

instance = ec2.Instance(instance_id)

try:
    # ---------- CONFIRMATION ----------
    confirm = input(f"Are you sure you want to terminate {instance_id}? (yes/no): ")

    if confirm.lower() != "yes":
        print("Termination cancelled.")
        exit()

    # ---------- TERMINATE ----------
    print("Terminating instance...")
    response = instance.terminate()

    print("Waiting for termination...")
    instance.wait_until_terminated()

    print(f"Instance {instance_id} terminated successfully.")

except Exception as e:
    print("Error:", str(e))