import boto3
import time

# ---------- CONFIG ----------
REGION = "us-east-1"
AMI_ID = "ami-0ec10929233384c7f"  # Ubuntu (N. Virginia)
INSTANCE_TYPE = "t3.micro"
KEY_NAME = "----------" #keyname without .pem extension

# ---------- CREATE EC2 ----------
ec2 = boto3.resource("ec2", region_name=REGION)

print(" Launching EC2 instance...")

instances = ec2.create_instances(
    ImageId=AMI_ID,
    MinCount=1,
    MaxCount=1,
    InstanceType=INSTANCE_TYPE,
    KeyName=KEY_NAME,

    # Auto install nginx
    UserData="""#!/bin/bash
    apt update -y
    apt install nginx -y
    systemctl start nginx
    systemctl enable nginx
    """,

    TagSpecifications=[
        {
            "ResourceType": "instance",
            "Tags": [
                {"Key": "Name", "Value": "nginxinstance"}
            ]
        }
    ]
)

instance = instances[0]

print(f" Instance ID: {instance.id}")

# ---------- WAIT FOR RUNNING ----------
print(" Waiting for instance to start...")

instance.wait_until_running()

# Reload to get updated info
instance.load()

# ---------- OUTPUT ----------
print(" Instance is running!")
print(f" Public IP: {instance.public_ip_address}")
print(f" Open in browser: http://{instance.public_ip_address}")