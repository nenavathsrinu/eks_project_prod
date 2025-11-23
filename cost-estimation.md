# AWS EKS Cost Estimation - ap-south-1 Region

## Overview
This document provides a detailed cost breakdown for running a production EKS cluster in the ap-south-1 (Mumbai) region with the architecture described in the design documents.

**Note:** All costs are in USD and are approximate. Actual costs may vary based on usage, data transfer, and AWS pricing changes.

---

## Monthly Cost Breakdown

### 1. EKS Control Plane
**Service:** Amazon EKS
**Cost:** $0.10 per hour
**Monthly Cost:** $0.10 × 24 hours × 30 days = **$72.00/month**

**Details:**
- Fixed cost regardless of cluster size
- Includes API server, etcd, scheduler, controller manager
- Highly available across multiple AZs
- No additional charges for control plane logs (first 5GB free)

---

### 2. EC2 Instances (Worker Nodes)

#### Configuration
- **Instance Type:** t3.medium
- **Quantity:** 3 nodes (1 per AZ)
- **OS:** Amazon Linux 2 (EKS Optimized AMI)

#### Pricing (ap-south-1)
- **t3.medium (On-Demand):** $0.0416/hour
- **Monthly per instance:** $0.0416 × 24 × 30 = **$29.95**
- **Total for 3 nodes:** $29.95 × 3 = **$89.85/month**

#### Alternative: Reserved Instances (1-year term)
- **t3.medium (1-year RI, No Upfront):** ~$0.025/hour
- **Monthly per instance:** $0.025 × 24 × 30 = **$18.00**
- **Total for 3 nodes:** $18.00 × 3 = **$54.00/month**
- **Savings:** ~40% discount

#### Alternative: Spot Instances
- **t3.medium (Spot):** ~$0.0125/hour (70% discount)
- **Monthly per instance:** $0.0125 × 24 × 30 = **$9.00**
- **Total for 3 nodes:** $9.00 × 3 = **$27.00/month**
- **Note:** Not recommended for production workloads due to interruption risk

---

### 3. EBS Volumes (Node Storage)

#### Configuration
- **Volume Type:** gp3 (General Purpose SSD)
- **Size:** 20 GB per node
- **Quantity:** 3 volumes (1 per node)

#### Pricing (ap-south-1)
- **gp3 Storage:** $0.1024 per GB/month
- **Monthly per volume:** 20 GB × $0.1024 = **$2.05**
- **Total for 3 volumes:** $2.05 × 3 = **$6.15/month**

**Note:** gp3 includes 3,000 IOPS and 125 MB/s baseline performance at no additional cost.

---

### 4. NAT Gateways

#### Configuration
- **Quantity:** 3 NAT Gateways (1 per AZ for HA)
- **Availability:** 24/7

#### Pricing (ap-south-1)
- **NAT Gateway Hourly:** $0.045/hour
- **Monthly per gateway:** $0.045 × 24 × 30 = **$32.40**
- **Total for 3 gateways:** $32.40 × 3 = **$97.20/month**

#### Data Transfer
- **Data Processing:** $0.045 per GB
- **Estimated:** 100 GB/month = **$4.50/month**
- **Total NAT Gateway Cost:** $97.20 + $4.50 = **$101.70/month**

**Cost Optimization Tip:** Use single NAT Gateway to reduce cost to ~$36.90/month, but this reduces high availability.

---

### 5. Internet Gateway
**Cost:** **$0.00/month** (Free)

---

### 6. VPC and Networking

#### VPC
- **VPC:** Free
- **Subnets:** Free
- **Route Tables:** Free
- **Internet Gateway:** Free

#### Elastic IPs (for NAT Gateways)
- **3 Elastic IPs:** Free (when attached to NAT Gateway)
- **Unattached EIPs:** $0.005/hour = $3.60/month (not applicable)

**Total VPC/Networking:** **$0.00/month**

---

### 7. Security Groups and NACLs
**Cost:** **$0.00/month** (Free)

---

### 8. IAM Roles and Policies
**Cost:** **$0.00/month** (Free)

---

### 9. CloudWatch Logs

#### Configuration
- **Log Retention:** 7 days
- **Estimated Log Volume:** 10 GB/month

#### Pricing (ap-south-1)
- **First 5 GB:** Free
- **Additional 5 GB:** 5 GB × $0.50 = **$2.50/month**

**Total CloudWatch Logs:** **$2.50/month**

---

### 10. CloudWatch Metrics and Alarms

#### Metrics
- **Custom Metrics:** First 10,000 metrics free
- **Standard Metrics:** Free (included with EC2/EKS)

#### Alarms
- **First 10 alarms:** Free
- **Additional alarms:** $0.10 per alarm/month

**Estimated:** **$0.00/month** (within free tier)

---

### 11. KMS (Key Management Service)

#### Configuration
- **1 KMS Key:** For EKS encryption
- **Key Type:** Customer Managed Key

#### Pricing (ap-south-1)
- **Key:** $1.00/month
- **API Requests:** First 20,000 free, then $0.03 per 10,000 requests
- **Estimated API Requests:** 5,000/month = **$0.00**

**Total KMS:** **$1.00/month**

---

### 12. Data Transfer Costs

#### Outbound Data Transfer
- **First 100 GB/month:** Free (to internet)
- **Additional:** $0.09 per GB

#### Inter-AZ Data Transfer
- **Within same region:** $0.01 per GB
- **Estimated:** 50 GB/month = **$0.50/month**

**Total Data Transfer:** **$0.50/month**

---

### 13. Load Balancer (Application Load Balancer)

#### Configuration
- **Type:** Application Load Balancer
- **Availability:** Multi-AZ

#### Pricing (ap-south-1)
- **Hourly:** $0.0225/hour
- **Monthly:** $0.0225 × 24 × 30 = **$16.20/month**
- **LCU (Load Balancer Capacity Units):** ~$0.008 per LCU-hour
- **Estimated LCU:** 10 LCU-hours/day = $0.08/day = **$2.40/month**

**Total ALB:** **$18.60/month**

**Note:** Only if using ALB. Can use NLB or ClusterIP for internal services.

---

## Total Monthly Cost Summary

### Base Configuration (On-Demand Instances)

| Component | Monthly Cost |
|-----------|--------------|
| EKS Control Plane | $72.00 |
| EC2 Instances (3x t3.medium) | $89.85 |
| EBS Volumes (3x 20GB) | $6.15 |
| NAT Gateways (3x) | $101.70 |
| CloudWatch Logs | $2.50 |
| KMS | $1.00 |
| Data Transfer | $0.50 |
| ALB (optional) | $18.60 |
| **TOTAL** | **$292.30/month** |

### With Reserved Instances (1-year term)

| Component | Monthly Cost |
|-----------|--------------|
| EKS Control Plane | $72.00 |
| EC2 Instances (3x t3.medium RI) | $54.00 |
| EBS Volumes (3x 20GB) | $6.15 |
| NAT Gateways (3x) | $101.70 |
| CloudWatch Logs | $2.50 |
| KMS | $1.00 |
| Data Transfer | $0.50 |
| ALB (optional) | $18.60 |
| **TOTAL** | **$256.45/month** |
| **Savings vs On-Demand:** | **$35.85/month (12%)** |

### Cost-Optimized Configuration (Single NAT Gateway)

| Component | Monthly Cost |
|-----------|--------------|
| EKS Control Plane | $72.00 |
| EC2 Instances (3x t3.medium) | $89.85 |
| EBS Volumes (3x 20GB) | $6.15 |
| NAT Gateway (1x) | $36.90 |
| CloudWatch Logs | $2.50 |
| KMS | $1.00 |
| Data Transfer | $0.50 |
| ALB (optional) | $18.60 |
| **TOTAL** | **$227.50/month** |
| **Savings:** | **$64.80/month (22%)** |

**Note:** Single NAT Gateway reduces high availability but significantly reduces cost.

---

## Annual Cost Projections

### On-Demand Configuration
- **Monthly:** $292.30
- **Annual:** $3,507.60

### With Reserved Instances
- **Monthly:** $256.45
- **Annual:** $3,077.40
- **Annual Savings:** $430.20

### Cost-Optimized (Single NAT)
- **Monthly:** $227.50
- **Annual:** $2,730.00
- **Annual Savings:** $777.60

---

## Cost Optimization Recommendations

### 1. Use Reserved Instances
- **Savings:** ~40% on EC2 costs
- **Commitment:** 1 or 3 years
- **Best for:** Stable, predictable workloads

### 2. Consider Spot Instances (Non-Critical Workloads)
- **Savings:** Up to 70% on EC2 costs
- **Risk:** Interruption possible
- **Best for:** Batch jobs, development, testing

### 3. Single NAT Gateway (If HA Not Critical)
- **Savings:** ~$65/month
- **Trade-off:** Reduced high availability
- **Best for:** Development, staging environments

### 4. Right-Size Instances
- Monitor actual usage
- Downsize if over-provisioned
- Use CloudWatch metrics to guide decisions

### 5. Auto-Scaling
- Scale down during off-hours
- Scale up only when needed
- Use cluster autoscaler for automatic scaling

### 6. EBS Optimization
- Use gp3 instead of gp2 (better price/performance)
- Consider smaller disk sizes if not needed
- Use EBS snapshots for backups (charged separately)

### 7. CloudWatch Logs
- Set appropriate retention periods
- Use log filtering to reduce volume
- Consider exporting to S3 for long-term storage

### 8. Data Transfer Optimization
- Minimize inter-AZ data transfer
- Use CloudFront for static content
- Consider VPC endpoints for AWS services

---

## Additional Costs to Consider

### 1. Container Registry (ECR)
- **Storage:** $0.10 per GB/month
- **Data Transfer:** Free within same region
- **Estimated:** $5-10/month (depends on image count/size)

### 2. S3 (for Terraform State, Backups)
- **Storage:** $0.023 per GB/month
- **Requests:** Minimal cost
- **Estimated:** $1-5/month

### 3. Route53 (if using custom domains)
- **Hosted Zone:** $0.50/month per zone
- **Queries:** $0.40 per million queries
- **Estimated:** $1-10/month

### 4. AWS Backup (if enabled)
- **Storage:** $0.095 per GB/month
- **Estimated:** $5-20/month (depends on backup size)

### 5. Additional Services
- **Secrets Manager:** $0.40 per secret/month
- **Systems Manager:** Free tier available
- **CloudTrail:** First trail free, $2.00 per 100,000 events

---

## Cost Monitoring

### AWS Cost Explorer
- Track spending over time
- Forecast future costs
- Identify cost drivers
- Set budgets and alerts

### AWS Budgets
- Set monthly cost budgets
- Receive alerts when thresholds are exceeded
- Track costs by service, tag, etc.

### Cost Allocation Tags
- Tag resources for cost tracking
- Group costs by project, environment, team
- Enable detailed cost analysis

---

## Sample Budget Alerts

### Recommended Alerts
1. **Monthly Budget:** $300
   - Alert at 80%: $240
   - Alert at 100%: $300

2. **Daily Budget:** $10
   - Alert at 120%: $12

3. **Service-Specific:**
   - EC2: $100/month
   - NAT Gateway: $110/month
   - Data Transfer: $20/month

---

## Cost Comparison: Other Regions

| Region | EKS Control Plane | t3.medium (On-Demand) | NAT Gateway |
|--------|-------------------|----------------------|-------------|
| ap-south-1 (Mumbai) | $0.10/hr | $0.0416/hr | $0.045/hr |
| us-east-1 (N. Virginia) | $0.10/hr | $0.0416/hr | $0.045/hr |
| eu-west-1 (Ireland) | $0.10/hr | $0.0464/hr | $0.045/hr |
| ap-southeast-1 (Singapore) | $0.10/hr | $0.0464/hr | $0.045/hr |

**Note:** Prices are similar across regions, with minor variations.

---

## Conclusion

### Base Monthly Cost: ~$292/month
### With Optimizations: ~$227-256/month

**Key Takeaways:**
1. EKS control plane is fixed cost ($72/month)
2. EC2 instances are the largest variable cost
3. NAT Gateways can be significant (consider single NAT for dev/staging)
4. Reserved Instances provide substantial savings
5. Auto-scaling helps optimize costs dynamically

**Next Steps:**
1. Review actual usage after 1 month
2. Right-size instances based on metrics
3. Consider Reserved Instances for production
4. Set up cost alerts and budgets
5. Regularly review and optimize

---

**Last Updated:** [Current Date]
**AWS Pricing Source:** AWS Pricing Calculator (ap-south-1 region)
**Note:** Prices are subject to change. Verify current pricing on AWS website.



