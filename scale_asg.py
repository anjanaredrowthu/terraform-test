#!/usr/bin/env python3
import argparse
import os
import sys

import boto3
from botocore.exceptions import ClientError


def parse_args():
    parser = argparse.ArgumentParser(
        description="Update an Auto Scaling Group desired capacity."
    )
    parser.add_argument(
        "--asg-name",
        required=True,
        help="Name of the Auto Scaling Group to scale.",
    )
    parser.add_argument(
        "--desired-capacity",
        type=int,
        required=True,
        help="Desired number of instances in the Auto Scaling Group.",
    )
    parser.add_argument(
        "--region",
        default=os.environ.get("AWS_REGION", "us-east-1"),
        help="AWS region to use (default: env AWS_REGION or us-east-1).",
    )
    return parser.parse_args()


def update_asg_capacity(asg_name: str, desired_capacity: int, region: str):
    client = boto3.client("autoscaling", region_name=region)

    try:
        client.update_auto_scaling_group(
            AutoScalingGroupName=asg_name,
            DesiredCapacity=desired_capacity,
        )
    except ClientError as exc:
        print(f"Error updating Auto Scaling Group: {exc}", file=sys.stderr)
        return False

    print(
        f"Requested desired capacity {desired_capacity} for Auto Scaling Group '{asg_name}' in {region}."
    )
    return True


if __name__ == "__main__":
    args = parse_args()
    success = update_asg_capacity(args.asg_name, args.desired_capacity, args.region)
    sys.exit(0 if success else 1)
