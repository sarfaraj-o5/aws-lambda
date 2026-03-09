# list all EC2 instances and stop those with low utilization
import boto3

def lambda_handler(event, context):
    ec2 = boto3.client('ec2')
    instances = ec2.describe_instances(Filters=[{"Name": "instance-state-name", "Values": ["running"]}])

    for reservation in instances['Reservations']:
        for instance in reservation['Instances']:
            # Add logic to check utilization metrics and stop instances 
            pass