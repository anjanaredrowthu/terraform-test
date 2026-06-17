# terraform-test

This repository contains Terraform configuration to deploy a simple AWS environment with:
- VPC
- public subnet
- Internet Gateway
- Route Table and association
- Security Group for SSH and HTTP
- Launch Template
- Auto Scaling Group
- Single EC2 instance

It also includes a Python script to update the desired capacity of the Auto Scaling Group.

## Prerequisites

- Terraform installed
- Python 3 installed
- AWS CLI configured with credentials for your AWS account
- `boto3` installed for Python script execution

## Terraform Execution

1. Open a terminal in the repository root.
2. Initialize Terraform:

```bash
terraform init
```

3. Review the execution plan:

```bash
terraform plan
```

4. Apply the configuration:

```bash
terraform apply
```

5. Confirm the apply when prompted.

6. To destroy the resources when finished:

```bash
terraform destroy
```

## Python Script Execution

The repository includes `scale_asg.py`, which updates an existing Auto Scaling Group desired capacity.

1. Install dependencies:

```bash
python3 -m pip install -r requirements.txt
```

2. Run the script with the ASG name and desired capacity:

```bash
python3 scale_asg.py --asg-name web-asg --desired-capacity 2
```

3. Optionally specify the AWS region:

```bash
python3 scale_asg.py --asg-name web-asg --desired-capacity 2 --region us-east-1
```

## Notes

- Ensure your AWS credentials are set in the environment or configured with AWS CLI.
- The Terraform provider region is currently set in `provider.tf` to `us-east-1`.
- Modify variable defaults in `variables.tf` to change network or instance settings.
