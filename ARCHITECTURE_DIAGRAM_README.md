# AWS EKS Architecture Diagram

## Generated Diagram

The AWS EKS architecture diagram has been successfully generated!

**File:** `architecture-diagram.png`

## Diagram Contents

The diagram shows:

### Network Architecture
- **VPC**: 10.0.0.0/16 in ap-south-1 (Mumbai) region
- **3 Availability Zones**: ap-south-1a, ap-south-1b, ap-south-1c
- **6 Subnets**: 3 public subnets and 3 private subnets (2 per AZ)
- **Internet Gateway**: For public internet access
- **3 NAT Gateways**: One per AZ for high availability

### EKS Components
- **EKS Control Plane**: AWS-managed Kubernetes control plane
- **3 Node Groups**: Worker nodes distributed across 3 AZs
- **Application Load Balancer**: For traffic distribution

### Security
- **Security Groups**: Cluster, Node, and ALB security groups
- **IAM Roles**: Cluster role and node role with proper permissions

### AWS Services
- **CloudWatch**: Logs and metrics
- **S3**: Terraform state storage
- **Route53**: Optional DNS service

## Regenerating the Diagram

If you need to regenerate the diagram:

```bash
python generate_aws_diagram_simple.py
```

## Alternative Methods

### Method 1: Using diagrams library (Professional AWS Icons)
```bash
pip install diagrams
python generate_aws_diagram.py
```
**Note:** Requires Graphviz to be installed

### Method 2: Using matplotlib (Current Method)
```bash
pip install matplotlib pillow
python generate_aws_diagram_simple.py
```

### Method 3: Online Tools
1. Visit https://mermaid.live/
2. Copy Mermaid code from `architecture-diagram.md`
3. Generate and download PNG

## Diagram Features

- **High Resolution**: 300 DPI for print quality
- **Color Coded**: Different colors for VPC, AZs, subnets, and services
- **Clear Labels**: All components clearly labeled with IP ranges
- **Connection Arrows**: Shows data flow and relationships

## Usage

The diagram can be used for:
- Architecture documentation
- Team presentations
- Client proposals
- Technical documentation
- Training materials

## File Location

The generated PNG file is located at:
```
./architecture-diagram.png
```

---

**Last Generated:** [Current Date]
**Tool Used:** matplotlib
**Resolution:** 300 DPI
**Format:** PNG



