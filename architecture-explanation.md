# EKS Architecture End-to-End Explanation

## Overview
This document provides a comprehensive explanation of the AWS EKS (Elastic Kubernetes Service) architecture deployed in the ap-south-1 (Mumbai) region with production-grade security and high availability.

## 1. Network Architecture

### 1.1 VPC (Virtual Private Cloud)
- **Purpose**: Isolated network environment for all EKS resources
- **CIDR**: 10.0.0.0/16 (65,536 IP addresses)
- **Region**: ap-south-1 (Mumbai, India)
- **Multi-AZ Design**: Ensures high availability across 3 availability zones

### 1.2 Availability Zones (AZs)
We use 3 availability zones for maximum resilience:
- **ap-south-1a**: Primary zone
- **ap-south-1b**: Secondary zone
- **ap-south-1c**: Tertiary zone

**Why 3 AZs?**
- Prevents single point of failure
- Allows for rolling updates without downtime
- Meets AWS best practices for production workloads

### 1.3 Subnet Strategy

#### Public Subnets (3 subnets, one per AZ)
- **Purpose**: Host NAT Gateways and Application Load Balancers
- **Internet Access**: Direct via Internet Gateway
- **IP Ranges**:
  - ap-south-1a: 10.0.1.0/24 (256 IPs)
  - ap-south-1b: 10.0.2.0/24 (256 IPs)
  - ap-south-1c: 10.0.3.0/24 (256 IPs)

#### Private Subnets (3 subnets, one per AZ)
- **Purpose**: Host EKS worker nodes (compute resources)
- **Internet Access**: Outbound only via NAT Gateways
- **Security**: No direct internet ingress, reducing attack surface
- **IP Ranges**:
  - ap-south-1a: 10.0.11.0/24 (256 IPs)
  - ap-south-1b: 10.0.12.0/24 (256 IPs)
  - ap-south-1c: 10.0.13.0/24 (256 IPs)

**Why Separate Public/Private?**
- **Security**: Worker nodes don't need direct internet access
- **Cost**: NAT Gateways only in public subnets
- **Best Practice**: Defense in depth security model

## 2. Networking Components

### 2.1 Internet Gateway (IGW)
- **Function**: Provides internet connectivity to public subnets
- **Purpose**: Allows NAT Gateways and ALBs to access internet
- **Traffic**: Bidirectional (ingress and egress)

### 2.2 NAT Gateways (3 instances)
- **Location**: One per public subnet (one per AZ)
- **Function**: Provides outbound internet access for private subnets
- **High Availability**: Each NAT Gateway is zone-specific, ensuring resilience
- **Cost Consideration**: ~$32/month per NAT Gateway + data transfer

**Why NAT Gateways?**
- Worker nodes need to pull container images
- Nodes need to communicate with AWS APIs
- Nodes need to send logs to CloudWatch

### 2.3 Route Tables
- **Public Route Table**: Routes 0.0.0.0/0 → Internet Gateway
- **Private Route Tables** (3): Each routes 0.0.0.0/0 → Zone-specific NAT Gateway

## 3. EKS Components

### 3.1 EKS Control Plane
- **Type**: AWS Managed Service
- **Components**:
  - **API Server**: Kubernetes API endpoint
  - **etcd**: Distributed key-value store for cluster state
  - **Scheduler**: Assigns pods to nodes
  - **Controller Manager**: Manages cluster state

**Key Features**:
- Highly available across multiple AZs
- Automatic backups and updates
- AWS handles patching and maintenance
- Endpoint access control via security groups

### 3.2 EKS Node Groups (Worker Nodes)
- **Deployment**: One node group per AZ (3 total)
- **Instance Type**: Configurable (e.g., t3.medium, m5.large)
- **Scaling**: Auto-scaling enabled
- **Networking**: Deployed in private subnets

**Node Group Functions**:
- Run containerized applications (pods)
- Execute workloads scheduled by control plane
- Store container images locally
- Send metrics and logs to CloudWatch

## 4. Security Architecture

### 4.1 Security Groups

#### EKS Cluster Security Group
- **Inbound Rules**:
  - Port 443 (HTTPS) from Node Security Group (control plane communication)
  - Port 10250 (kubelet) from Node Security Group
- **Outbound Rules**: All traffic allowed
- **Purpose**: Controls access to EKS control plane API

#### Node Group Security Group
- **Inbound Rules**:
  - Port 1025-65535 from Cluster Security Group (pod-to-pod communication)
  - Port 443 (HTTPS) from Cluster Security Group
  - Port 22 (SSH) from bastion/VPN (optional, for troubleshooting)
- **Outbound Rules**: All traffic allowed (via NAT Gateway)
- **Purpose**: Controls access to worker nodes

#### ALB Security Group
- **Inbound Rules**:
  - Port 80 (HTTP) from 0.0.0.0/0
  - Port 443 (HTTPS) from 0.0.0.0/0
- **Outbound Rules**: All traffic allowed
- **Purpose**: Controls access to Application Load Balancer

### 4.2 IAM Roles and Policies

#### EKS Cluster Role
**Attached Policies**:
- `AmazonEKSClusterPolicy`: Allows EKS to create/manage cluster resources
- `AmazonEKSServicePolicy`: Allows EKS to manage service-linked roles

**Trust Relationship**: EKS service can assume this role

#### EKS Node Role
**Attached Policies**:
- `AmazonEKSWorkerNodePolicy`: Allows nodes to join cluster
- `AmazonEKS_CNI_Policy`: Allows nodes to configure networking
- `AmazonEC2ContainerRegistryReadOnly`: Allows nodes to pull images from ECR
- `AmazonSSMManagedInstanceCore`: Allows SSM access for troubleshooting
- `CloudWatchAgentServerPolicy`: Allows nodes to send logs/metrics

**Trust Relationship**: EC2 service can assume this role

#### Service Account Roles (IRSA)
- **Purpose**: IAM Roles for Service Accounts
- **Function**: Allows pods to access AWS services without storing credentials
- **Example Use Cases**: S3 access, DynamoDB access, SQS access

### 4.3 Network Security
- **Private Subnets**: Worker nodes isolated from internet
- **Security Groups**: Least privilege access
- **NACLs**: Network ACLs at subnet level (default allow all, can be restricted)
- **VPC Flow Logs**: Enable for network traffic monitoring

### 4.4 Encryption
- **EBS Volumes**: Encrypted at rest (AWS KMS)
- **Secrets**: Kubernetes secrets encrypted at rest
- **In-Transit**: TLS/SSL for all API communications
- **Container Images**: Stored in ECR with encryption

## 5. High Availability Design

### 5.1 Multi-AZ Deployment
- **Control Plane**: Automatically distributed across AZs by AWS
- **Node Groups**: Deployed across all 3 AZs
- **Subnets**: Redundant in each AZ
- **NAT Gateways**: One per AZ for zone-level resilience

### 5.2 Auto Scaling
- **Cluster Autoscaler**: Automatically adjusts node count based on demand
- **Horizontal Pod Autoscaler**: Scales pods within nodes
- **Vertical Pod Autoscaler**: Adjusts pod resource requests

### 5.3 Load Balancing
- **Application Load Balancer**: Distributes traffic across pods
- **Network Load Balancer**: For high-performance scenarios
- **Internal ALB**: For internal service-to-service communication

## 6. Monitoring and Logging

### 6.1 CloudWatch Integration
- **Control Plane Logs**: API server, audit, authenticator, scheduler, controller manager
- **Node Logs**: kubelet, container runtime logs
- **Metrics**: CPU, memory, network, disk utilization
- **Alarms**: Automated alerts for critical events

### 6.2 Container Insights
- **Real-time Metrics**: Pod and node performance
- **Log Aggregation**: Centralized logging
- **Dashboards**: Pre-built and custom dashboards

## 7. Data Flow Examples

### 7.1 External User Request
```
Internet → IGW → ALB (Public Subnet) → Node (Private Subnet) → Pod → Response
```

### 7.2 Container Image Pull
```
Node (Private Subnet) → NAT Gateway → Internet → ECR → Image Download
```

### 7.3 Control Plane Communication
```
Node → Security Group → EKS Control Plane (AWS Managed) → Response
```

### 7.4 Log Shipping
```
Node → NAT Gateway → CloudWatch Logs → Storage and Analysis
```

## 8. Best Practices Implemented

1. **Network Isolation**: Private subnets for compute resources
2. **Least Privilege**: Security groups with minimal required access
3. **Multi-AZ**: High availability across availability zones
4. **Encryption**: Data encrypted at rest and in transit
5. **Monitoring**: Comprehensive logging and metrics
6. **IAM**: Role-based access with IRSA for pods
7. **Auto Scaling**: Dynamic resource allocation
8. **Immutable Infrastructure**: Infrastructure as Code (Terraform)

## 9. Disaster Recovery

- **Backup Strategy**: etcd backups managed by AWS
- **Multi-Region**: Can be extended to multiple regions
- **State Management**: Terraform state in S3 with versioning
- **Recovery Time Objective (RTO)**: Minutes (with proper configuration)
- **Recovery Point Objective (RPO)**: Near-zero (with persistent volumes)

## 10. Compliance and Governance

- **Audit Logs**: All API calls logged to CloudTrail
- **VPC Flow Logs**: Network traffic logging
- **Resource Tagging**: Consistent tagging for cost allocation
- **IAM Policies**: Enforce organizational policies
- **Security Scanning**: Container image scanning in ECR



