# EKS Cluster Deployment - Team Presentation

## Executive Summary

This presentation covers the end-to-end deployment of a production-ready Amazon EKS (Elastic Kubernetes Service) cluster in the ap-south-1 (Mumbai) region. The architecture follows AWS best practices for security, high availability, and cost optimization.

---

## 1. Architecture Overview

### 1.1 High-Level Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                    Internet                                  │
└──────────────────────┬──────────────────────────────────────┘
                       │
                       ▼
┌─────────────────────────────────────────────────────────────┐
│              VPC: 10.0.0.0/16 (ap-south-1)                  │
│                                                              │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐     │
│  │   AZ-1a      │  │   AZ-1b      │  │   AZ-1c      │     │
│  │              │  │              │  │              │     │
│  │ Public:      │  │ Public:      │  │ Public:      │     │
│  │ 10.0.1.0/24  │  │ 10.0.2.0/24  │  │ 10.0.3.0/24  │     │
│  │ [NAT GW]     │  │ [NAT GW]     │  │ [NAT GW]     │     │
│  │              │  │              │  │              │     │
│  │ Private:     │  │ Private:     │  │ Private:     │     │
│  │ 10.0.11.0/24 │  │ 10.0.12.0/24 │  │ 10.0.13.0/24 │     │
│  │ [EKS Nodes]  │  │ [EKS Nodes]  │  │ [EKS Nodes]  │     │
│  └──────────────┘  └──────────────┘  └──────────────┘     │
│                                                              │
│  ┌──────────────────────────────────────────────────────┐  │
│  │         EKS Control Plane (AWS Managed)              │  │
│  │  - API Server, etcd, Scheduler, Controller Manager   │  │
│  └──────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────┘
```

### 1.2 Key Components

1. **VPC**: Isolated network environment
2. **Subnets**: 6 subnets total (3 public, 3 private)
3. **NAT Gateways**: 3 gateways for high availability
4. **EKS Cluster**: Managed Kubernetes control plane
5. **Node Groups**: Worker nodes running in private subnets
6. **Security Groups**: Network-level firewall rules
7. **IAM Roles**: Fine-grained access control

---

## 2. Network Architecture Deep Dive

### 2.1 VPC Design

**Why This Design?**
- **Isolation**: Complete network isolation from other AWS resources
- **Scalability**: Large CIDR block (10.0.0.0/16) supports growth
- **Security**: Private subnets prevent direct internet access to nodes

**CIDR Allocation:**
```
VPC:           10.0.0.0/16
Public AZ-1a:  10.0.1.0/24
Public AZ-1b:  10.0.2.0/24
Public AZ-1c:  10.0.3.0/24
Private AZ-1a: 10.0.11.0/24
Private AZ-1b: 10.0.12.0/24
Private AZ-1c: 10.0.13.0/24
```

### 2.2 Subnet Strategy

#### Public Subnets
- **Purpose**: Host NAT Gateways and Load Balancers
- **Internet Access**: Direct via Internet Gateway
- **Security**: Can receive traffic from internet

#### Private Subnets
- **Purpose**: Host EKS worker nodes
- **Internet Access**: Outbound only via NAT Gateway
- **Security**: No direct internet ingress
- **Best Practice**: Defense in depth

### 2.3 Routing

**Public Subnets:**
```
0.0.0.0/0 → Internet Gateway
```

**Private Subnets:**
```
0.0.0.0/0 → NAT Gateway (zone-specific)
```

**Why Zone-Specific NAT Gateways?**
- High availability: If one AZ fails, others continue working
- Performance: Lower latency within same AZ
- Cost: ~$32/month per NAT Gateway

---

## 3. EKS Components

### 3.1 Control Plane (AWS Managed)

**Components:**
- **API Server**: Kubernetes API endpoint
- **etcd**: Cluster state storage
- **Scheduler**: Pod placement decisions
- **Controller Manager**: Manages cluster state

**Key Features:**
- ✅ Highly available (multi-AZ)
- ✅ Automatic backups
- ✅ AWS handles patching
- ✅ Encrypted at rest
- ✅ Audit logging enabled

**Access Control:**
- Private endpoint: Always enabled
- Public endpoint: Configurable CIDR restrictions
- Security groups: Control network access

### 3.2 Worker Nodes (Node Groups)

**Deployment:**
- 3 node groups (one per AZ)
- Auto-scaling enabled
- Instance type: t3.medium (configurable)
- Disk: 20GB per node (configurable)

**Node Functions:**
1. Run containerized applications (pods)
2. Execute workloads scheduled by control plane
3. Store container images locally
4. Send metrics/logs to CloudWatch

**Scaling Configuration:**
- Minimum: 2 nodes
- Maximum: 10 nodes
- Desired: 3 nodes (1 per AZ)

---

## 4. Security Architecture

### 4.1 Security Groups

#### Cluster Security Group
```
Inbound:
  - Port 443 (HTTPS) from Node Security Group
  - Port 10250 (kubelet) from Node Security Group

Outbound:
  - All traffic allowed
```

#### Node Security Group
```
Inbound:
  - Port 443 (HTTPS) from Cluster Security Group
  - Port 1025-65535 (TCP/UDP) from Node Security Group (pod-to-pod)
  - Port 10250 (kubelet) from Cluster Security Group
  - Port 22 (SSH) from allowed CIDR blocks

Outbound:
  - All traffic allowed (via NAT Gateway)
```

#### ALB Security Group
```
Inbound:
  - Port 80 (HTTP) from 0.0.0.0/0
  - Port 443 (HTTPS) from 0.0.0.0/0

Outbound:
  - All traffic allowed
```

### 4.2 IAM Roles and Policies

#### EKS Cluster Role
**Policies:**
- `AmazonEKSClusterPolicy`: Manage cluster resources
- `AmazonEKSServicePolicy`: Manage service-linked roles

**Trust:** EKS service can assume this role

#### EKS Node Role
**Policies:**
- `AmazonEKSWorkerNodePolicy`: Join cluster
- `AmazonEKS_CNI_Policy`: Configure networking
- `AmazonEC2ContainerRegistryReadOnly`: Pull images from ECR
- `AmazonSSMManagedInstanceCore`: SSM access for troubleshooting
- `CloudWatchAgentServerPolicy`: Send logs/metrics

**Trust:** EC2 service can assume this role

#### IRSA (IAM Roles for Service Accounts)
- **Purpose**: Pod-level AWS permissions
- **How it works**: Kubernetes service accounts mapped to IAM roles
- **Use cases**: S3 access, DynamoDB access, SQS access
- **Security**: No credentials stored in pods

### 4.3 Encryption

**At Rest:**
- EBS volumes: Encrypted with AWS KMS
- Kubernetes secrets: Encrypted with KMS
- etcd: Encrypted by AWS

**In Transit:**
- TLS/SSL for all API communications
- mTLS for pod-to-pod communication (via CNI)

### 4.4 Network Security

- **Private Subnets**: Nodes isolated from internet
- **Security Groups**: Least privilege access
- **NACLs**: Network ACLs at subnet level
- **VPC Flow Logs**: Network traffic monitoring (optional)

---

## 5. High Availability Design

### 5.1 Multi-AZ Deployment

**Why 3 Availability Zones?**
1. **Resilience**: Survives AZ failure
2. **Rolling Updates**: Update one AZ at a time
3. **AWS Best Practice**: Recommended for production

**Distribution:**
- Control Plane: Automatically distributed by AWS
- Node Groups: One per AZ
- NAT Gateways: One per AZ
- Subnets: Redundant in each AZ

### 5.2 Auto Scaling

**Cluster Autoscaler:**
- Automatically adjusts node count
- Scales based on pod scheduling needs
- Respects min/max constraints

**Horizontal Pod Autoscaler (HPA):**
- Scales pods within nodes
- Based on CPU/memory metrics
- Custom metrics supported

**Vertical Pod Autoscaler (VPA):**
- Adjusts pod resource requests
- Prevents over/under-provisioning

### 5.3 Load Balancing

**Application Load Balancer (ALB):**
- Layer 7 load balancing
- SSL/TLS termination
- Path-based routing
- Health checks

**Network Load Balancer (NLB):**
- Layer 4 load balancing
- High performance
- Static IP addresses

---

## 6. Monitoring and Logging

### 6.1 CloudWatch Integration

**Control Plane Logs:**
- API server logs
- Audit logs
- Authenticator logs
- Scheduler logs
- Controller manager logs

**Node Logs:**
- kubelet logs
- Container runtime logs
- Application logs

**Metrics:**
- CPU utilization
- Memory utilization
- Network I/O
- Disk I/O
- Pod metrics

### 6.2 Container Insights

**Features:**
- Real-time metrics
- Log aggregation
- Pre-built dashboards
- Custom dashboards
- Alarms and notifications

---

## 7. Data Flow Examples

### 7.1 External User Request
```
1. User → Internet
2. Internet → Internet Gateway
3. Internet Gateway → ALB (Public Subnet)
4. ALB → Node (Private Subnet)
5. Node → Pod
6. Pod → Response (reverse path)
```

### 7.2 Container Image Pull
```
1. Node (Private Subnet)
2. → NAT Gateway
3. → Internet
4. → ECR (Elastic Container Registry)
5. → Image Download
```

### 7.3 Control Plane Communication
```
1. Node
2. → Security Group (allowed)
3. → EKS Control Plane (AWS Managed)
4. → Response
```

### 7.4 Log Shipping
```
1. Node
2. → NAT Gateway
3. → CloudWatch Logs
4. → Storage and Analysis
```

---

## 8. Terraform Infrastructure as Code

### 8.1 Module Structure

```
terraform/
├── main.tf                 # Main configuration
├── variables.tf            # Input variables
├── outputs.tf             # Output values
├── terraform.tfvars       # Variable values
└── modules/
    ├── vpc/               # VPC module
    ├── security-groups/   # Security groups module
    ├── iam/               # IAM roles module
    ├── eks/               # EKS cluster module
    └── node-groups/       # Node groups module
```

### 8.2 Deployment Steps

1. **Initialize Terraform:**
   ```bash
   cd terraform
   terraform init
   ```

2. **Review Plan:**
   ```bash
   terraform plan
   ```

3. **Apply Configuration:**
   ```bash
   terraform apply
   ```

4. **Configure kubectl:**
   ```bash
   aws eks update-kubeconfig --region ap-south-1 --name production-eks-cluster
   ```

5. **Verify Cluster:**
   ```bash
   kubectl get nodes
   kubectl get pods --all-namespaces
   ```

### 8.3 Key Terraform Features

- **Modular Design**: Reusable modules
- **State Management**: S3 backend (recommended)
- **Version Control**: Git-friendly
- **Idempotency**: Safe to run multiple times
- **Dependency Management**: Automatic resource ordering

---

## 9. Best Practices Implemented

### 9.1 Security
✅ Network isolation (private subnets)
✅ Least privilege (security groups)
✅ Encryption at rest and in transit
✅ IAM roles (no hardcoded credentials)
✅ IRSA for pod-level permissions
✅ Audit logging enabled

### 9.2 High Availability
✅ Multi-AZ deployment
✅ Auto-scaling enabled
✅ Load balancing
✅ Health checks
✅ Rolling updates

### 9.3 Monitoring
✅ CloudWatch integration
✅ Container Insights
✅ Log aggregation
✅ Metrics collection
✅ Alarms and notifications

### 9.4 Cost Optimization
✅ Right-sized instances
✅ Auto-scaling (scale down when not needed)
✅ Reserved Instances (optional)
✅ Spot Instances (optional for non-critical workloads)

---

## 10. Operational Procedures

### 10.1 Cluster Access

**Prerequisites:**
- AWS CLI configured
- kubectl installed
- Appropriate IAM permissions

**Connect to Cluster:**
```bash
aws eks update-kubeconfig --region ap-south-1 --name production-eks-cluster
kubectl get nodes
```

### 10.2 Node Management

**View Nodes:**
```bash
kubectl get nodes -o wide
```

**Drain Node (for maintenance):**
```bash
kubectl drain <node-name> --ignore-daemonsets --delete-emptydir-data
```

**Scale Node Group:**
```bash
# Update terraform.tfvars
# desired_size = 5
terraform apply
```

### 10.3 Application Deployment

**Deploy Application:**
```bash
kubectl apply -f deployment.yaml
kubectl get pods
kubectl get services
```

**Expose Service:**
```bash
kubectl expose deployment my-app --type=LoadBalancer
```

### 10.4 Monitoring

**View Logs:**
```bash
kubectl logs <pod-name>
kubectl logs -f <pod-name>  # Follow logs
```

**View Metrics:**
- CloudWatch Console
- Container Insights Dashboard
- kubectl top nodes
- kubectl top pods

---

## 11. Troubleshooting Guide

### 11.1 Common Issues

**Nodes Not Joining Cluster:**
- Check IAM role permissions
- Verify security group rules
- Check subnet configuration
- Review CloudWatch logs

**Pods Not Starting:**
- Check resource limits
- Verify image pull permissions
- Review pod events: `kubectl describe pod <pod-name>`
- Check node capacity

**Network Connectivity Issues:**
- Verify security group rules
- Check route tables
- Review VPC Flow Logs
- Test NAT Gateway connectivity

### 11.2 Useful Commands

```bash
# Cluster info
kubectl cluster-info

# Node details
kubectl describe node <node-name>

# Pod details
kubectl describe pod <pod-name>

# Events
kubectl get events --sort-by=.metadata.creationTimestamp

# Resource usage
kubectl top nodes
kubectl top pods
```

---

## 12. Next Steps

### 12.1 Immediate Actions
1. ✅ Review and customize `terraform.tfvars`
2. ✅ Configure S3 backend for Terraform state
3. ✅ Review security group rules
4. ✅ Set up CloudWatch alarms
5. ✅ Configure kubectl access

### 12.2 Post-Deployment
1. Install cluster autoscaler
2. Configure Container Insights
3. Set up CI/CD pipeline
4. Deploy monitoring stack (Prometheus/Grafana)
5. Configure backup strategy
6. Set up disaster recovery plan

### 12.3 Optimization
1. Right-size instances based on workload
2. Consider Reserved Instances for cost savings
3. Implement pod disruption budgets
4. Configure resource quotas
5. Set up network policies

---

## 13. Support and Resources

### 13.1 Documentation
- AWS EKS User Guide
- Kubernetes Documentation
- Terraform AWS Provider Docs

### 13.2 AWS Support
- AWS Support Plans
- AWS Forums
- AWS Knowledge Center

### 13.3 Team Contacts
- Infrastructure Team: [Contact Info]
- Security Team: [Contact Info]
- DevOps Team: [Contact Info]

---

## Questions and Discussion

**Q&A Session**

Please feel free to ask questions about:
- Architecture decisions
- Security configurations
- Cost optimization
- Operational procedures
- Troubleshooting

---

**End of Presentation**



