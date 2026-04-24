import boto3

# ---------- CONFIG ----------
REGION = "us-east-1"
AMI_ID = "ami-0ec10929233384c7f"
INSTANCE_TYPE = "t3.micro"
KEY_NAME = "--------" #keyname without .pem extension

# ---------- USER INPUT ----------
try:
    count = int(input("Enter number of EC2 instances to create: "))
    if count <= 0:
        print("Please enter a valid number (>0)")
        exit()
except ValueError:
    print("Invalid input. Enter a number.")
    exit()

# ---------- CONNECT ----------
ec2 = boto3.resource("ec2", region_name=REGION)

print(f"Launching {count} EC2 instance(s)...")

# ---------- CREATE INSTANCES ----------
instances = ec2.create_instances(
    ImageId=AMI_ID,
    MinCount=count,
    MaxCount=count,
    InstanceType=INSTANCE_TYPE,
    KeyName=KEY_NAME,

    UserData="""#!/bin/bash
    apt update -y
    apt install nginx -y
    systemctl start nginx
    """,

    TagSpecifications=[
        {
            "ResourceType": "instance",
            "Tags": [{"Key": "Name", "Value": "MultiInstance"}]
        }
    ]
)

# ---------- WAIT & PRINT DETAILS ----------
for i, instance in enumerate(instances, start=1):
    print(f"Waiting for Instance {i} ({instance.id}) to start...")
    instance.wait_until_running()
    instance.load()

    print(f"Instance {i} Ready")
    print(f"ID: {instance.id}")
    print(f"Public IP: {instance.public_ip_address}")
    print("-" * 40)

print("All instances are up and running!")