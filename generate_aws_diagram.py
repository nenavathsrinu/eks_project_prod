#!/usr/bin/env python3
"""
Generate AWS Architecture Diagram using diagrams library
Creates a professional AWS architecture diagram with proper AWS icons

Prerequisites:
    pip install diagrams

Usage:
    python generate_aws_diagram.py
"""

try:
    from diagrams import Diagram, Cluster, Edge
    from diagrams.aws.compute import EKS, EC2
    from diagrams.aws.network import VPC, InternetGateway, NATGateway, RouteTable, ALB
    from diagrams.aws.security import IAM, SecurityGroup
    from diagrams.aws.management import Cloudwatch
    from diagrams.aws.storage import S3
    from diagrams.aws.network import PublicSubnet, PrivateSubnet
    from diagrams.onprem.network import Internet
except ImportError:
    print("❌ 'diagrams' library not installed")
    print("\nInstall it with:")
    print("  pip install diagrams")
    print("\nAlso install Graphviz:")
    print("  Windows: Download from https://graphviz.org/download/")
    print("  macOS: brew install graphviz")
    print("  Linux: sudo apt-get install graphviz")
    exit(1)

def create_eks_architecture():
    """Create AWS EKS Architecture Diagram"""
    
    with Diagram("AWS EKS Architecture - ap-south-1", 
                 filename="architecture-diagram",
                 outformat="png",
                 show=False,
                 direction="TB"):
        
        # Internet
        internet = Internet("Internet")
        
        # VPC Cluster
        with Cluster("VPC: 10.0.0.0/16\nap-south-1 (Mumbai)"):
            
            # Internet Gateway
            igw = InternetGateway("Internet\nGateway")
            
            # Availability Zone 1
            with Cluster("Availability Zone: ap-south-1a"):
                with Cluster("Public Subnet\n10.0.1.0/24"):
                    nat1 = NATGateway("NAT Gateway 1")
                
                with Cluster("Private Subnet\n10.0.11.0/24"):
                    node1 = EC2("EKS Node\nGroup 1")
            
            # Availability Zone 2
            with Cluster("Availability Zone: ap-south-1b"):
                with Cluster("Public Subnet\n10.0.2.0/24"):
                    nat2 = NATGateway("NAT Gateway 2")
                
                with Cluster("Private Subnet\n10.0.12.0/24"):
                    node2 = EC2("EKS Node\nGroup 2")
            
            # Availability Zone 3
            with Cluster("Availability Zone: ap-south-1c"):
                with Cluster("Public Subnet\n10.0.3.0/24"):
                    nat3 = NATGateway("NAT Gateway 3")
                
                with Cluster("Private Subnet\n10.0.13.0/24"):
                    node3 = EC2("EKS Node\nGroup 3")
            
            # EKS Control Plane
            eks_cluster = EKS("EKS Control Plane\n(AWS Managed)")
            
            # Load Balancer
            alb = ALB("Application\nLoad Balancer")
            
            # Security Groups
            with Cluster("Security Groups"):
                sg_cluster = SecurityGroup("EKS Cluster\nSecurity Group")
                sg_node = SecurityGroup("Node Group\nSecurity Group")
                sg_alb = SecurityGroup("ALB\nSecurity Group")
            
            # IAM Roles
            with Cluster("IAM Roles"):
                iam_cluster = IAM("EKS Cluster\nRole")
                iam_node = IAM("EKS Node\nRole")
        
        # AWS Services
        with Cluster("AWS Services"):
            cloudwatch = Cloudwatch("CloudWatch\nLogs & Metrics")
            s3 = S3("S3 Bucket\n(Terraform State)")
        
        # Connections
        internet >> Edge(label="Internet Traffic") >> igw
        igw >> Edge() >> nat1
        igw >> Edge() >> nat2
        igw >> Edge() >> nat3
        
        nat1 >> Edge(label="Outbound") >> node1
        nat2 >> Edge(label="Outbound") >> node2
        nat3 >> Edge(label="Outbound") >> node3
        
        node1 >> Edge(label="Control Plane") >> eks_cluster
        node2 >> Edge(label="Control Plane") >> eks_cluster
        node3 >> Edge(label="Control Plane") >> eks_cluster
        
        alb >> Edge(label="Traffic") >> node1
        alb >> Edge(label="Traffic") >> node2
        alb >> Edge(label="Traffic") >> node3
        
        eks_cluster >> Edge() >> sg_cluster
        node1 >> Edge() >> sg_node
        node2 >> Edge() >> sg_node
        node3 >> Edge() >> sg_node
        alb >> Edge() >> sg_alb
        
        iam_cluster >> Edge(label="Permissions") >> eks_cluster
        iam_node >> Edge(label="Permissions") >> node1
        iam_node >> Edge(label="Permissions") >> node2
        iam_node >> Edge(label="Permissions") >> node3
        
        eks_cluster >> Edge(label="Logs") >> cloudwatch
        node1 >> Edge(label="Metrics") >> cloudwatch
        node2 >> Edge(label="Metrics") >> cloudwatch
        node3 >> Edge(label="Metrics") >> cloudwatch

if __name__ == "__main__":
    print("Generating AWS EKS Architecture Diagram...")
    print("This may take a few moments...\n")
    
    try:
        create_eks_architecture()
        print("✅ Success! Diagram generated: architecture-diagram.png")
        print("\nFile location: ./architecture-diagram.png")
    except Exception as e:
        print(f"❌ Error generating diagram: {e}")
        print("\nTroubleshooting:")
        print("1. Ensure Graphviz is installed and in PATH")
        print("2. Check that 'diagrams' library is installed: pip install diagrams")
        print("3. On Windows, download Graphviz from: https://graphviz.org/download/")
        exit(1)



