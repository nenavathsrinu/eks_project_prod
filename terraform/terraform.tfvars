# AWS Configuration
aws_region = "ap-south-1"

# Environment Configuration
environment  = "prod"
project_name = "eks-cluster"

# VPC Configuration
vpc_cidr = "10.0.0.0/16"

# EKS Cluster Configuration
cluster_name    = "production-eks-cluster"
cluster_version = "1.28"

# Security Configuration
allowed_cidr_blocks = ["10.0.0.0/16"]
public_access_cidrs = ["YOUR_OFFICE_IP/32"] # Restrict to your office IP in production

# Node Group Configuration
node_groups = {
  main = {
    instance_types = ["t3.medium"]
    capacity_type  = "ON_DEMAND"
    min_size       = 2
    max_size       = 10
    desired_size   = 3
    disk_size      = 20
    ami_type       = "AL2_x86_64"
  }
}


