terraform {
  required_version = ">= 1.0"

  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
    tls = {
      source  = "hashicorp/tls"
      version = "~> 4.0"
    }
  }

  #backend "s3" {
    # Configure your S3 backend here
    # bucket = "your-terraform-state-bucket"
    # key    = "eks-cluster/terraform.tfstate"
    # region = "ap-south-1"
    # encrypt = true
  #}
}

provider "aws" {
  region = var.aws_region
  profile = "project"

  default_tags {
    tags = {
      Environment = var.environment
      Project     = var.project_name
      ManagedBy   = "Terraform"
    }
  }
}

# Data sources
data "aws_availability_zones" "available" {
  state = "available"
}

data "aws_caller_identity" "current" {}

# VPC Module
module "vpc" {
  source = "./modules/vpc"

  vpc_cidr             = var.vpc_cidr
  availability_zones   = slice(data.aws_availability_zones.available.names, 0, 3)
  environment          = var.environment
  project_name         = var.project_name
  enable_nat_gateway   = true
  single_nat_gateway   = false
  enable_dns_hostnames = true
  enable_dns_support   = true
}

# Security Groups Module
module "security_groups" {
  source = "./modules/security-groups"

  vpc_id              = module.vpc.vpc_id
  environment         = var.environment
  project_name        = var.project_name
  allowed_cidr_blocks = var.allowed_cidr_blocks
}

# IAM Roles Module
module "iam" {
  source = "./modules/iam"

  cluster_name = var.cluster_name
  environment  = var.environment
  project_name = var.project_name
}

# EKS Cluster Module
module "eks" {
  source = "./modules/eks"

  cluster_name    = var.cluster_name
  cluster_version = var.cluster_version

  vpc_id     = module.vpc.vpc_id
  subnet_ids = module.vpc.private_subnet_ids

  cluster_security_group_id = module.security_groups.cluster_security_group_id
  node_security_group_id    = module.security_groups.node_security_group_id

  cluster_role_arn = module.iam.cluster_role_arn
  node_role_arn    = module.iam.node_role_arn

  endpoint_private_access = true
  endpoint_public_access  = true
  public_access_cidrs     = var.public_access_cidrs

  enable_cluster_log_types = ["api", "audit", "authenticator", "controllerManager", "scheduler"]

  environment = var.environment
  project_name = var.project_name
}

# EKS Node Groups Module
module "node_groups" {
  source = "./modules/node-groups"

  cluster_name    = module.eks.cluster_name
  cluster_version = var.cluster_version

  subnet_ids = module.vpc.private_subnet_ids

  node_security_group_id = module.security_groups.node_security_group_id
  node_role_arn          = module.iam.node_role_arn

  node_groups = var.node_groups

  environment = var.environment
  project_name = var.project_name
}

