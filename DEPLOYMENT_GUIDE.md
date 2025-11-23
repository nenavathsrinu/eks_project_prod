# EKS Cluster Deployment Guide

## Step-by-Step Deployment Instructions

This guide walks you through deploying the EKS cluster from scratch.

---

## Prerequisites Checklist

Before starting, ensure you have:

- [ ] AWS Account with admin/appropriate permissions
- [ ] AWS CLI installed (`aws --version`)
- [ ] AWS CLI configured (`aws configure`)
- [ ] Terraform >= 1.0 installed (`terraform version`)
- [ ] kubectl installed (`kubectl version --client`)
- [ ] Git installed
- [ ] S3 bucket for Terraform state (optional but recommended)

---

## Step 1: AWS CLI Configuration

1. **Install AWS CLI** (if not installed):
   ```bash
   # Windows (PowerShell)
   winget install Amazon.AWSCLI
   
   # macOS
   brew install awscli
   
   # Linux
   curl "https://awscli.amazonaws.com/awscli-exe-linux-x86_64.zip" -o "awscliv2.zip"
   unzip awscliv2.zip
   sudo ./aws/install
   ```

2. **Configure AWS CLI:**
   ```bash
   aws configure
   ```
   
   Enter:
   - AWS Access Key ID
   - AWS Secret Access Key
   - Default region: `ap-south-1`
   - Default output format: `json`

3. **Verify configuration:**
   ```bash
   aws sts get-caller-identity
   ```

---

## Step 2: Prepare Terraform State Backend (Recommended)

1. **Create S3 bucket for Terraform state:**
   ```bash
   aws s3 mb s3://your-terraform-state-bucket --region ap-south-1
   ```

2. **Enable versioning:**
   ```bash
   aws s3api put-bucket-versioning \
     --bucket your-terraform-state-bucket \
     --versioning-configuration Status=Enabled
   ```

3. **Enable encryption:**
   ```bash
   aws s3api put-bucket-encryption \
     --bucket your-terraform-state-bucket \
     --server-side-encryption-configuration '{
       "Rules": [{
         "ApplyServerSideEncryptionByDefault": {
           "SSEAlgorithm": "AES256"
         }
       }]
     }'
   ```

4. **Create DynamoDB table for state locking:**
   ```bash
   aws dynamodb create-table \
     --table-name terraform-state-lock \
     --attribute-definitions AttributeName=LockID,AttributeType=S \
     --key-schema AttributeName=LockID,KeyType=HASH \
     --billing-mode PAY_PER_REQUEST \
     --region ap-south-1
   ```

5. **Update `terraform/main.tf` backend configuration:**
   ```hcl
   backend "s3" {
     bucket         = "your-terraform-state-bucket"
     key            = "eks-cluster/terraform.tfstate"
     region         = "ap-south-1"
     encrypt        = true
     dynamodb_table = "terraform-state-lock"
   }
   ```

---

## Step 3: Configure Terraform Variables

1. **Navigate to terraform directory:**
   ```bash
   cd terraform
   ```

2. **Copy example variables file:**
   ```bash
   cp terraform.tfvars.example terraform.tfvars
   ```

3. **Edit `terraform.tfvars` with your values:**
   ```hcl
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
   # IMPORTANT: Restrict this to your office IP or VPN CIDR
   allowed_cidr_blocks = ["10.0.0.0/16"]
   public_access_cidrs = ["YOUR_OFFICE_IP/32"]  # e.g., "203.0.113.0/24"
   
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
   ```

**Important Security Note:**
- Replace `YOUR_OFFICE_IP/32` with your actual office IP or VPN CIDR block
- Restrict `public_access_cidrs` to specific IPs in production

---

## Step 4: Initialize Terraform

1. **Initialize Terraform:**
   ```bash
   terraform init
   ```

   This will:
   - Download required providers (AWS, TLS)
   - Initialize backend (if configured)
   - Set up modules

2. **Verify initialization:**
   ```bash
   terraform version
   terraform providers
   ```

---

## Step 5: Review Terraform Plan

1. **Generate execution plan:**
   ```bash
   terraform plan
   ```

2. **Review the plan carefully:**
   - Check resource counts
   - Verify region (ap-south-1)
   - Review security group rules
   - Check IAM roles and policies
   - Verify subnet configurations

3. **Save plan to file (optional):**
   ```bash
   terraform plan -out=tfplan
   ```

---

## Step 6: Deploy Infrastructure

1. **Apply Terraform configuration:**
   ```bash
   terraform apply
   ```
   
   Or if you saved the plan:
   ```bash
   terraform apply tfplan
   ```

2. **Confirm deployment:**
   - Type `yes` when prompted
   - Wait for deployment to complete (15-20 minutes)

3. **Monitor progress:**
   - Terraform will show progress for each resource
   - EKS cluster creation takes ~10-15 minutes
   - Node groups take ~5-10 minutes

---

## Step 7: Verify Deployment

1. **Check Terraform outputs:**
   ```bash
   terraform output
   ```

2. **Verify VPC:**
   ```bash
   aws ec2 describe-vpcs --filters "Name=tag:Name,Values=eks-cluster-vpc"
   ```

3. **Verify EKS cluster:**
   ```bash
   aws eks describe-cluster --name production-eks-cluster --region ap-south-1
   ```

4. **Verify node groups:**
   ```bash
   aws eks list-nodegroups --cluster-name production-eks-cluster --region ap-south-1
   ```

---

## Step 8: Configure kubectl

1. **Update kubeconfig:**
   ```bash
   aws eks update-kubeconfig \
     --region ap-south-1 \
     --name production-eks-cluster
   ```

2. **Verify kubectl access:**
   ```bash
   kubectl cluster-info
   kubectl get nodes
   ```

3. **Check node status:**
   ```bash
   kubectl get nodes -o wide
   ```

   Expected output:
   ```
   NAME                                          STATUS   ROLES    AGE   VERSION
   ip-10-0-11-xxx.ap-south-1.compute.internal   Ready    <none>   5m    v1.28.x
   ip-10-0-12-xxx.ap-south-1.compute.internal   Ready    <none>   5m    v1.28.x
   ip-10-0-13-xxx.ap-south-1.compute.internal   Ready    <none>   5m    v1.28.x
   ```

---

## Step 9: Post-Deployment Configuration

### 9.1 Install Cluster Autoscaler

1. **Download cluster autoscaler:**
   ```bash
   curl -o cluster-autoscaler-autodiscover.yaml \
     https://raw.githubusercontent.com/kubernetes/autoscaler/master/cluster-autoscaler/cloudprovider/aws/examples/cluster-autoscaler-autodiscover.yaml
   ```

2. **Edit the file:**
   - Replace `<YOUR CLUSTER NAME>` with `production-eks-cluster`
   - Update image tag to match your Kubernetes version

3. **Apply the manifest:**
   ```bash
   kubectl apply -f cluster-autoscaler-autodiscover.yaml
   ```

### 9.2 Enable Container Insights

1. **Create CloudWatch namespace:**
   ```bash
   ClusterName=production-eks-cluster
   RegionName=ap-south-1
   FluentBitHttpPort='2020'
   FluentBitReadFromHead='Off'
   [[ ${FluentBitReadFromHead} = 'On' ]] && FluentBitReadFromTail='Off'|| FluentBitReadFromTail='On'
   [[ -z ${FluentBitHttpPort} ]] && FluentBitHttpPort='2020'
   [[ -z ${FluentBitReadFromHead} ]] && FluentBitReadFromHead='Off'
   [[ -z ${FluentBitReadFromTail} ]] && FluentBitReadFromTail='On'
   ```

2. **Download and apply Fluent Bit:**
   ```bash
   curl https://raw.githubusercontent.com/aws-samples/amazon-cloudwatch-container-insights/latest/k8s-deployment-manifest-templates/deployment-mode/daemonset/container-insights-monitoring/quickstart/cwagent-fluent-bit-quickstart.yaml | \
     sed 's/{{cluster_name}}/'${ClusterName}'/;s/{{region_name}}/'${RegionName}'/;s/{{http_server_toggle}}/On/;s/{{http_server_port}}/'${FluentBitHttpPort}'/;s/{{read_from_head}}/'${FluentBitReadFromHead}'/;s/{{read_from_tail}}/'${FluentBitReadFromTail}'/' | \
     kubectl apply -f -
   ```

### 9.3 Install Metrics Server

1. **Download metrics server:**
   ```bash
   kubectl apply -f https://github.com/kubernetes-sigs/metrics-server/releases/latest/download/components.yaml
   ```

2. **Verify installation:**
   ```bash
   kubectl top nodes
   kubectl top pods
   ```

---

## Step 10: Test Deployment

1. **Deploy a test application:**
   ```bash
   kubectl create deployment nginx --image=nginx
   kubectl expose deployment nginx --port=80 --type=LoadBalancer
   ```

2. **Check pod status:**
   ```bash
   kubectl get pods
   kubectl get services
   ```

3. **Access the application:**
   ```bash
   kubectl get service nginx
   # Note the EXTERNAL-IP and access it in a browser
   ```

4. **Clean up test:**
   ```bash
   kubectl delete deployment nginx
   kubectl delete service nginx
   ```

---

## Step 11: Security Hardening

### 11.1 Restrict EKS API Endpoint

1. **Update `terraform/modules/eks/main.tf`:**
   ```hcl
   public_access_cidrs = ["YOUR_OFFICE_IP/32", "YOUR_VPN_CIDR"]
   ```

2. **Apply changes:**
   ```bash
   terraform apply
   ```

### 11.2 Enable VPC Flow Logs

1. **Create IAM role for VPC Flow Logs:**
   ```bash
   aws iam create-role \
     --role-name vpc-flow-logs-role \
     --assume-role-policy-document '{
       "Version": "2012-10-17",
       "Statement": [{
         "Effect": "Allow",
         "Principal": {"Service": "vpc-flow-logs.amazonaws.com"},
         "Action": "sts:AssumeRole"
       }]
     }'
   ```

2. **Attach policy:**
   ```bash
   aws iam put-role-policy \
     --role-name vpc-flow-logs-role \
     --policy-name vpc-flow-logs-policy \
     --policy-document '{
       "Version": "2012-10-17",
       "Statement": [{
         "Effect": "Allow",
         "Action": [
           "logs:CreateLogGroup",
           "logs:CreateLogStream",
           "logs:PutLogEvents",
           "logs:DescribeLogGroups",
           "logs:DescribeLogStreams"
         ],
         "Resource": "*"
       }]
     }'
   ```

3. **Enable VPC Flow Logs:**
   ```bash
   VPC_ID=$(terraform output -raw vpc_id)
   ROLE_ARN=$(aws iam get-role --role-name vpc-flow-logs-role --query 'Role.Arn' --output text)
   
   aws ec2 create-flow-logs \
     --resource-type VPC \
     --resource-ids $VPC_ID \
     --traffic-type ALL \
     --log-destination-type cloud-watch-logs \
     --log-group-name /aws/vpc/flow-logs \
     --deliver-logs-permission-arn $ROLE_ARN
   ```

---

## Step 12: Monitoring Setup

### 12.1 Set Up CloudWatch Alarms

1. **Create SNS topic for alerts:**
   ```bash
   aws sns create-topic --name eks-alerts
   aws sns subscribe \
     --topic-arn arn:aws:sns:ap-south-1:ACCOUNT_ID:eks-alerts \
     --protocol email \
     --notification-endpoint your-email@example.com
   ```

2. **Create CloudWatch alarms:**
   - CPU utilization > 80%
   - Memory utilization > 80%
   - Node count < minimum
   - Pod failures

### 12.2 Access CloudWatch Dashboards

1. **Navigate to CloudWatch Console:**
   - Go to AWS Console → CloudWatch
   - View Container Insights dashboard
   - Check EKS cluster logs

---

## Troubleshooting

### Issue: Terraform fails with permission errors

**Solution:**
- Verify AWS credentials: `aws sts get-caller-identity`
- Check IAM permissions for EKS, EC2, VPC, IAM
- Ensure you have admin or appropriate permissions

### Issue: Nodes not joining cluster

**Solution:**
```bash
# Check node group status
aws eks describe-nodegroup \
  --cluster-name production-eks-cluster \
  --nodegroup-name production-eks-cluster-main

# Check CloudWatch logs
aws logs tail /aws/eks/production-eks-cluster/cluster --follow

# Verify security groups
aws ec2 describe-security-groups --filters "Name=tag:Name,Values=*eks*"
```

### Issue: kubectl access denied

**Solution:**
```bash
# Verify AWS credentials
aws sts get-caller-identity

# Re-configure kubeconfig
aws eks update-kubeconfig --region ap-south-1 --name production-eks-cluster

# Check IAM permissions for EKS access
```

### Issue: Pods stuck in Pending

**Solution:**
```bash
# Check pod events
kubectl describe pod <pod-name>

# Check node resources
kubectl top nodes

# Check node capacity
kubectl describe node <node-name>
```

---

## Cleanup (If Needed)

**⚠️ WARNING:** This will delete all resources!

```bash
# Destroy infrastructure
terraform destroy

# Confirm deletion
# Type 'yes' when prompted
```

**Note:** Some resources (like EBS volumes, load balancers) may have deletion protection. Remove protection first if needed.

---

## Next Steps

After successful deployment:

1. ✅ Review [team-presentation.md](./team-presentation.md) for operational procedures
2. ✅ Set up CI/CD pipeline
3. ✅ Deploy applications
4. ✅ Configure monitoring and alerts
5. ✅ Set up backup strategy
6. ✅ Review and optimize costs

---

## Support

For issues:
1. Check AWS CloudWatch logs
2. Review Terraform state
3. Check AWS Service Health Dashboard
4. Review documentation files in this repository

---

**Deployment Time:** ~20-30 minutes
**Last Updated:** [Current Date]



