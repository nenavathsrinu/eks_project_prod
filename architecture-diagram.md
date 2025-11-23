# AWS EKS Architecture Diagram - ap-south-1

## Architecture Overview

```mermaid
graph TB
    subgraph Internet["🌐 Internet"]
    end

    subgraph VPC["VPC: 10.0.0.0/16<br/>ap-south-1"]
        subgraph AZ1["Availability Zone: ap-south-1a"]
            subgraph PublicSubnet1["Public Subnet 1<br/>10.0.1.0/24"]
                NAT1["NAT Gateway 1"]
                IGW["Internet Gateway"]
            end
            subgraph PrivateSubnet1["Private Subnet 1<br/>10.0.11.0/24"]
                EKSNode1["EKS Node Group 1<br/>(Worker Nodes)"]
            end
        end

        subgraph AZ2["Availability Zone: ap-south-1b"]
            subgraph PublicSubnet2["Public Subnet 2<br/>10.0.2.0/24"]
                NAT2["NAT Gateway 2"]
            end
            subgraph PrivateSubnet2["Private Subnet 2<br/>10.0.12.0/24"]
                EKSNode2["EKS Node Group 2<br/>(Worker Nodes)"]
            end
        end

        subgraph AZ3["Availability Zone: ap-south-1c"]
            subgraph PublicSubnet3["Public Subnet 3<br/>10.0.3.0/24"]
                NAT3["NAT Gateway 3"]
            end
            subgraph PrivateSubnet3["Private Subnet 3<br/>10.0.13.0/24"]
                EKSNode3["EKS Node Group 3<br/>(Worker Nodes)"]
            end
        end

        subgraph ControlPlane["EKS Control Plane<br/>(AWS Managed)"]
            EKSAPI["EKS API Server"]
            ETCD["etcd"]
            Scheduler["Scheduler"]
        end

        subgraph Security["Security Components"]
            ALB["Application Load Balancer"]
            SG1["Security Group: EKS Cluster"]
            SG2["Security Group: Node Group"]
            SG3["Security Group: ALB"]
        end

        subgraph IAM["IAM Roles & Policies"]
            ClusterRole["EKS Cluster Role"]
            NodeRole["EKS Node Role"]
            ServiceRole["Service Account Roles"]
        end
    end

    subgraph AWS["AWS Services"]
        CloudWatch["CloudWatch Logs"]
        S3["S3 Bucket<br/>(Terraform State)"]
        Route53["Route53<br/>(Optional)"]
    end

    Internet --> IGW
    IGW --> PublicSubnet1
    IGW --> PublicSubnet2
    IGW --> PublicSubnet3

    NAT1 --> EKSNode1
    NAT2 --> EKSNode2
    NAT3 --> EKSNode3

    EKSNode1 --> ControlPlane
    EKSNode2 --> ControlPlane
    EKSNode3 --> ControlPlane

    ControlPlane --> SG1
    EKSNode1 --> SG2
    EKSNode2 --> SG2
    EKSNode3 --> SG2
    ALB --> SG3

    ClusterRole --> ControlPlane
    NodeRole --> EKSNode1
    NodeRole --> EKSNode2
    NodeRole --> EKSNode3

    ControlPlane --> CloudWatch
    EKSNode1 --> CloudWatch
    EKSNode2 --> CloudWatch
    EKSNode3 --> CloudWatch

    style VPC fill:#e1f5ff
    style ControlPlane fill:#ff9999
    style Security fill:#ffcc99
    style IAM fill:#99ff99
    style AWS fill:#ffff99
```

## Network Architecture Details

### VPC Configuration
- **CIDR Block**: 10.0.0.0/16
- **Region**: ap-south-1 (Mumbai)
- **Availability Zones**: 3 (ap-south-1a, ap-south-1b, ap-south-1c)

### Subnet Configuration
Each AZ has:
- **Public Subnet**: For NAT Gateways and Load Balancers
  - AZ1: 10.0.1.0/24
  - AZ2: 10.0.2.0/24
  - AZ3: 10.0.3.0/24

- **Private Subnet**: For EKS Worker Nodes
  - AZ1: 10.0.11.0/24
  - AZ2: 10.0.12.0/24
  - AZ3: 10.0.13.0/24

### Security Groups
1. **EKS Cluster Security Group**: Controls access to EKS control plane
2. **Node Group Security Group**: Controls access to worker nodes
3. **ALB Security Group**: Controls access to Application Load Balancer

### IAM Roles
1. **EKS Cluster Role**: Allows EKS service to manage cluster resources
2. **EKS Node Role**: Allows worker nodes to join cluster and access AWS services
3. **Service Account Roles**: IRSA (IAM Roles for Service Accounts) for pod-level permissions

## Data Flow
1. **Internet → IGW → Public Subnets**: External traffic enters via Internet Gateway
2. **Public Subnets → NAT Gateways**: Outbound internet access for private subnets
3. **Private Subnets → EKS Nodes**: Worker nodes in private subnets for security
4. **EKS Nodes → Control Plane**: Nodes communicate with managed control plane
5. **Control Plane → CloudWatch**: Logging and monitoring



