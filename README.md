# AWS EKS Cluster Deployment - Production Ready

This repository contains a complete, production-ready AWS EKS (Elastic Kubernetes Service) cluster deployment for the ap-south-1 (Mumbai) region.

## 📋 Table of Contents

1. [Architecture Overview](#architecture-overview)
2. [Features](#features)
3. [Prerequisites](#prerequisites)
4. [Quick Start](#quick-start)
5. [Documentation](#documentation)
6. [Cost Estimation](#cost-estimation)
7. [Security](#security)
8. [Troubleshooting](#troubleshooting)

## 🏗️ Architecture Overview

This EKS cluster is designed with production-grade security and high availability:

- **Region:** ap-south-1 (Mumbai, India)
- **VPC:** 10.0.0.0/16 with 3 Availability Zones
- **Subnets:** 6 subnets (3 public, 3 private) - 2 subnets per AZ
- **EKS Cluster:** Managed Kubernetes control plane
- **Node Groups:** Auto-scaling worker nodes across 3 AZs
- **Security:** Security groups, IAM roles, encryption at rest and in transit
- **Networking:** NAT Gateways, Internet Gateway, route tables

### Architecture Diagram

See [architecture-diagram.md](./architecture-diagram.md) for a detailed Mermaid diagram.

**To generate PNG image:**
- **Easiest:** Open `generate-diagram.html` in browser and save as PNG
- **Automated:** See [GENERATE_PNG.md](./GENERATE_PNG.md) for all methods

## ✨ Features

### Security
- ✅ Private subnets for worker nodes (no direct internet access)
- ✅ Security groups with least privilege access
- ✅ IAM roles with fine-grained permissions
- ✅ Encryption at rest (KMS) and in transit (TLS)
- ✅ IRSA (IAM Roles for Service Accounts) support
- ✅ Audit logging enabled
- ✅ VPC Flow Logs ready

### High Availability
- ✅ Multi-AZ deployment (3 availability zones)
- ✅ Auto-scaling node groups
- ✅ Load balancer support
- ✅ Health checks and monitoring

### Monitoring & Logging
- ✅ CloudWatch integration
- ✅ Container Insights ready
- ✅ Cluster and node logging
- ✅ Metrics collection

### Infrastructure as Code
- ✅ Terraform modules
- ✅ Modular and reusable
- ✅ Version controlled
- ✅ Idempotent deployments

## 📚 Documentation

### 1. Architecture Diagram
**[architecture-diagram.md](./architecture-diagram.md)**
- Visual representation of the architecture
- Network topology
- Component relationships

### 2. Architecture Explanation
**[architecture-explanation.md](./architecture-explanation.md)**
- Detailed explanation of each component
- Design decisions and rationale
- Data flow examples
- Best practices

### 3. Team Presentation
**[team-presentation.md](./team-presentation.md)**
- End-to-end explanation for team members
- Operational procedures
- Troubleshooting guide
- Q&A ready format

### 4. Cost Estimation
**[cost-estimation.md](./cost-estimation.md)**
- Detailed monthly cost breakdown
- Cost optimization recommendations
- Annual projections
- Budget planning

### 5. Terraform Code
**[terraform/](./terraform/)**
- Complete infrastructure as code
- Modular structure
- Production-ready configuration

## 🚀 Quick Start

### Prerequisites

1. **AWS Account** with appropriate permissions
2. **AWS CLI** installed and configured
3. **Terraform** >= 1.0 installed
4. **kubectl** installed
5. **Git** installed

### Deployment Steps

1. **Clone the repository:**
   ```bash
   git clone <repository-url>
   cd eks_lunch
   ```

2. **Navigate to Terraform directory:**
   ```bash
   cd terraform
   ```

3. **Configure variables:**
   ```bash
   cp terraform.tfvars.example terraform.tfvars
   # Edit terraform.tfvars with your values
   ```

4. **Initialize Terraform:**
   ```bash
   terraform init
   ```

5. **Review the plan:**
   ```bash
   terraform plan
   ```

6. **Apply the configuration:**
   ```bash
   terraform apply
   ```

7. **Configure kubectl:**
   ```bash
   aws eks update-kubeconfig --region ap-south-1 --name production-eks-cluster
   ```

8. **Verify the cluster:**
   ```bash
   kubectl get nodes
   kubectl get pods --all-namespaces
   ```

## 💰 Cost Estimation

### Base Monthly Cost: ~$292/month

**Breakdown:**
- EKS Control Plane: $72/month
- EC2 Instances (3x t3.medium): $90/month
- NAT Gateways (3x): $102/month
- EBS Volumes: $6/month
- Other services: $22/month

**With Optimizations:**
- Reserved Instances: ~$256/month (12% savings)
- Single NAT Gateway: ~$228/month (22% savings)

See [cost-estimation.md](./cost-estimation.md) for detailed breakdown and optimization strategies.

## 🔒 Security

### Network Security
- Worker nodes in private subnets
- Security groups with least privilege
- NAT Gateways for outbound access only
- VPC isolation

### Access Control
- IAM roles for cluster and nodes
- IRSA for pod-level permissions
- Security group rules restrict access
- Encrypted secrets

### Encryption
- EBS volumes encrypted with KMS
- Kubernetes secrets encrypted
- TLS for all API communications
- etcd encrypted by AWS

## 📁 Project Structure

```
eks_lunch/
├── README.md                          # This file
├── architecture-diagram.md            # Architecture diagram (Mermaid)
├── architecture-explanation.md        # Detailed architecture explanation
├── team-presentation.md               # Team presentation document
├── cost-estimation.md                 # Cost breakdown and optimization
└── terraform/                         # Terraform infrastructure code
    ├── main.tf                        # Main Terraform configuration
    ├── variables.tf                   # Variable definitions
    ├── outputs.tf                     # Output values
    ├── terraform.tfvars.example      # Example variable values
    └── modules/                       # Terraform modules
        ├── vpc/                       # VPC module
        │   ├── main.tf
        │   ├── variables.tf
        │   └── outputs.tf
        ├── security-groups/           # Security groups module
        │   ├── main.tf
        │   ├── variables.tf
        │   └── outputs.tf
        ├── iam/                       # IAM roles module
        │   ├── main.tf
        │   ├── variables.tf
        │   └── outputs.tf
        ├── eks/                       # EKS cluster module
        │   ├── main.tf
        │   ├── variables.tf
        │   └── outputs.tf
        └── node-groups/               # Node groups module
            ├── main.tf
            ├── variables.tf
            └── outputs.tf
```

## 🔧 Configuration

### Key Variables

Edit `terraform/terraform.tfvars` to customize:

```hcl
aws_region = "ap-south-1"
environment = "prod"
project_name = "eks-cluster"
vpc_cidr = "10.0.0.0/16"
cluster_name = "production-eks-cluster"
cluster_version = "1.28"

# Node group configuration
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
```

## 🐛 Troubleshooting

### Common Issues

1. **Nodes not joining cluster:**
   - Check IAM role permissions
   - Verify security group rules
   - Review CloudWatch logs

2. **Pods not starting:**
   - Check resource limits
   - Verify image pull permissions
   - Review pod events

3. **Network connectivity issues:**
   - Verify security group rules
   - Check route tables
   - Review VPC Flow Logs

See [team-presentation.md](./team-presentation.md) for detailed troubleshooting guide.

## 📊 Monitoring

### CloudWatch
- Cluster logs: `/aws/eks/{cluster-name}/cluster`
- Node logs: Available via kubectl
- Metrics: CPU, memory, network, disk

### Container Insights
Enable Container Insights for enhanced monitoring:
```bash
aws eks update-cluster-config \
  --name production-eks-cluster \
  --logging '{"enable":["api","audit","authenticator","controllerManager","scheduler"]}'
```

## 🔄 Updates and Maintenance

### Cluster Updates
- Control plane updates: Managed by AWS
- Node updates: Managed via Terraform
- Kubernetes version: Update in `variables.tf`

### Scaling
- Horizontal: Update `desired_size` in `terraform.tfvars`
- Vertical: Change `instance_types` in `terraform.tfvars`
- Auto-scaling: Install cluster autoscaler

## 📝 Best Practices

1. **Use Terraform state backend:** Configure S3 backend for state management
2. **Tag resources:** All resources are tagged for cost tracking
3. **Monitor costs:** Set up AWS Budgets and alerts
4. **Regular backups:** Enable EBS snapshots for persistent volumes
5. **Security reviews:** Regularly review security group rules and IAM policies
6. **Update regularly:** Keep Kubernetes and Terraform versions updated

## 🤝 Contributing

1. Review the architecture documents
2. Test changes in a development environment
3. Update documentation as needed
4. Submit pull requests with clear descriptions

## 📄 License

This project is provided as-is for educational and production use.

## 📞 Support

For issues and questions:
1. Review the documentation files
2. Check AWS EKS documentation
3. Review Terraform AWS provider documentation
4. Contact your infrastructure team

## 🎯 Next Steps

After deployment:

1. ✅ Configure kubectl access
2. ✅ Install cluster autoscaler
3. ✅ Set up Container Insights
4. ✅ Configure CI/CD pipeline
5. ✅ Deploy monitoring stack (Prometheus/Grafana)
6. ✅ Set up backup strategy
7. ✅ Configure disaster recovery

## 📚 Additional Resources

- [AWS EKS User Guide](https://docs.aws.amazon.com/eks/)
- [Kubernetes Documentation](https://kubernetes.io/docs/)
- [Terraform AWS Provider](https://registry.terraform.io/providers/hashicorp/aws/latest/docs)
- [EKS Best Practices](https://aws.github.io/aws-eks-best-practices/)

---

**Last Updated:** [Current Date]
**Version:** 1.0.0
**Region:** ap-south-1 (Mumbai)

