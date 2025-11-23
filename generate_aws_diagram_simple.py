#!/usr/bin/env python3
"""
Simplified AWS Architecture Diagram Generator
Uses matplotlib and networkx to create a diagram if diagrams library is not available

Prerequisites:
    pip install matplotlib networkx pillow

Usage:
    python generate_aws_diagram_simple.py
"""

import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Circle, Rectangle
import numpy as np

def create_aws_diagram():
    """Create AWS EKS Architecture Diagram using matplotlib"""
    
    fig, ax = plt.subplots(1, 1, figsize=(20, 14))
    ax.set_xlim(0, 20)
    ax.set_ylim(0, 14)
    ax.axis('off')
    
    # Colors
    vpc_color = '#e1f5ff'
    az_color = '#f0f8ff'
    public_color = '#d4edda'
    private_color = '#fff3cd'
    eks_color = '#ff9999'
    security_color = '#ffcc99'
    iam_color = '#99ff99'
    aws_color = '#ffff99'
    
    # Title
    ax.text(10, 13.5, 'AWS EKS Architecture - ap-south-1 (Mumbai)', 
            ha='center', va='center', fontsize=20, fontweight='bold')
    
    # VPC Box
    vpc_box = FancyBboxPatch((0.5, 1), 19, 11.5, 
                             boxstyle="round,pad=0.5", 
                             facecolor=vpc_color, 
                             edgecolor='black', linewidth=2)
    ax.add_patch(vpc_box)
    ax.text(10, 12.2, 'VPC: 10.0.0.0/16', 
            ha='center', va='center', fontsize=14, fontweight='bold')
    
    # Internet Gateway
    igw_box = Rectangle((9, 11.5), 2, 0.8, facecolor='lightblue', edgecolor='black')
    ax.add_patch(igw_box)
    ax.text(10, 11.9, 'Internet\nGateway', ha='center', va='center', fontsize=9)
    
    # Internet
    internet_circle = Circle((10, 13), 0.5, facecolor='lightgray', edgecolor='black')
    ax.add_patch(internet_circle)
    ax.text(10, 13, 'Internet', ha='center', va='center', fontsize=10, fontweight='bold')
    
    # Arrow from Internet to IGW
    arrow1 = FancyArrowPatch((10, 12.5), (10, 12.3), 
                             arrowstyle='->', lw=2, color='black')
    ax.add_patch(arrow1)
    
    # Availability Zone 1
    az1_box = FancyBboxPatch((1, 7.5), 5.5, 3, 
                             boxstyle="round,pad=0.3", 
                             facecolor=az_color, 
                             edgecolor='blue', linewidth=1.5)
    ax.add_patch(az1_box)
    ax.text(3.75, 10.2, 'Availability Zone: ap-south-1a', 
            ha='center', va='center', fontsize=11, fontweight='bold')
    
    # Public Subnet 1
    pub1_box = FancyBboxPatch((1.2, 9), 2.3, 1.2, 
                              boxstyle="round,pad=0.2", 
                              facecolor=public_color, 
                              edgecolor='green', linewidth=1)
    ax.add_patch(pub1_box)
    ax.text(2.35, 9.8, 'Public Subnet 1\n10.0.1.0/24', 
            ha='center', va='center', fontsize=8)
    
    nat1_box = Rectangle((1.4, 9.2), 1.9, 0.5, facecolor='orange', edgecolor='black')
    ax.add_patch(nat1_box)
    ax.text(2.35, 9.45, 'NAT Gateway 1', ha='center', va='center', fontsize=7)
    
    # Private Subnet 1
    priv1_box = FancyBboxPatch((1.2, 7.5), 2.3, 1.2, 
                               boxstyle="round,pad=0.2", 
                               facecolor=private_color, 
                               edgecolor='orange', linewidth=1)
    ax.add_patch(priv1_box)
    ax.text(2.35, 8.3, 'Private Subnet 1\n10.0.11.0/24', 
            ha='center', va='center', fontsize=8)
    
    node1_box = Rectangle((1.4, 7.7), 1.9, 0.5, facecolor='lightcoral', edgecolor='black')
    ax.add_patch(node1_box)
    ax.text(2.35, 7.95, 'EKS Node 1', ha='center', va='center', fontsize=7)
    
    # Availability Zone 2
    az2_box = FancyBboxPatch((7.25, 7.5), 5.5, 3, 
                             boxstyle="round,pad=0.3", 
                             facecolor=az_color, 
                             edgecolor='blue', linewidth=1.5)
    ax.add_patch(az2_box)
    ax.text(10, 10.2, 'Availability Zone: ap-south-1b', 
            ha='center', va='center', fontsize=11, fontweight='bold')
    
    # Public Subnet 2
    pub2_box = FancyBboxPatch((7.45, 9), 2.3, 1.2, 
                              boxstyle="round,pad=0.2", 
                              facecolor=public_color, 
                              edgecolor='green', linewidth=1)
    ax.add_patch(pub2_box)
    ax.text(8.6, 9.8, 'Public Subnet 2\n10.0.2.0/24', 
            ha='center', va='center', fontsize=8)
    
    nat2_box = Rectangle((7.65, 9.2), 1.9, 0.5, facecolor='orange', edgecolor='black')
    ax.add_patch(nat2_box)
    ax.text(8.6, 9.45, 'NAT Gateway 2', ha='center', va='center', fontsize=7)
    
    # Private Subnet 2
    priv2_box = FancyBboxPatch((7.45, 7.5), 2.3, 1.2, 
                               boxstyle="round,pad=0.2", 
                               facecolor=private_color, 
                               edgecolor='orange', linewidth=1)
    ax.add_patch(priv2_box)
    ax.text(8.6, 8.3, 'Private Subnet 2\n10.0.12.0/24', 
            ha='center', va='center', fontsize=8)
    
    node2_box = Rectangle((7.65, 7.7), 1.9, 0.5, facecolor='lightcoral', edgecolor='black')
    ax.add_patch(node2_box)
    ax.text(8.6, 7.95, 'EKS Node 2', ha='center', va='center', fontsize=7)
    
    # Availability Zone 3
    az3_box = FancyBboxPatch((13.5, 7.5), 5.5, 3, 
                             boxstyle="round,pad=0.3", 
                             facecolor=az_color, 
                             edgecolor='blue', linewidth=1.5)
    ax.add_patch(az3_box)
    ax.text(16.25, 10.2, 'Availability Zone: ap-south-1c', 
            ha='center', va='center', fontsize=11, fontweight='bold')
    
    # Public Subnet 3
    pub3_box = FancyBboxPatch((13.7, 9), 2.3, 1.2, 
                              boxstyle="round,pad=0.2", 
                              facecolor=public_color, 
                              edgecolor='green', linewidth=1)
    ax.add_patch(pub3_box)
    ax.text(14.85, 9.8, 'Public Subnet 3\n10.0.3.0/24', 
            ha='center', va='center', fontsize=8)
    
    nat3_box = Rectangle((13.9, 9.2), 1.9, 0.5, facecolor='orange', edgecolor='black')
    ax.add_patch(nat3_box)
    ax.text(14.85, 9.45, 'NAT Gateway 3', ha='center', va='center', fontsize=7)
    
    # Private Subnet 3
    priv3_box = FancyBboxPatch((13.7, 7.5), 2.3, 1.2, 
                               boxstyle="round,pad=0.2", 
                               facecolor=private_color, 
                               edgecolor='orange', linewidth=1)
    ax.add_patch(priv3_box)
    ax.text(14.85, 8.3, 'Private Subnet 3\n10.0.13.0/24', 
            ha='center', va='center', fontsize=8)
    
    node3_box = Rectangle((13.9, 7.7), 1.9, 0.5, facecolor='lightcoral', edgecolor='black')
    ax.add_patch(node3_box)
    ax.text(14.85, 7.95, 'EKS Node 3', ha='center', va='center', fontsize=7)
    
    # EKS Control Plane
    eks_box = FancyBboxPatch((6, 4.5), 8, 1.5, 
                            boxstyle="round,pad=0.3", 
                            facecolor=eks_color, 
                            edgecolor='red', linewidth=2)
    ax.add_patch(eks_box)
    ax.text(10, 5.5, 'EKS Control Plane (AWS Managed)', 
            ha='center', va='center', fontsize=12, fontweight='bold')
    ax.text(10, 5, 'API Server | etcd | Scheduler | Controller Manager', 
            ha='center', va='center', fontsize=9)
    
    # Security Groups
    sg_box = FancyBboxPatch((1, 4.5), 4, 1.5, 
                           boxstyle="round,pad=0.3", 
                           facecolor=security_color, 
                           edgecolor='orange', linewidth=1.5)
    ax.add_patch(sg_box)
    ax.text(3, 5.5, 'Security Groups', 
            ha='center', va='center', fontsize=11, fontweight='bold')
    ax.text(3, 5, 'Cluster | Node | ALB', 
            ha='center', va='center', fontsize=9)
    
    # IAM Roles
    iam_box = FancyBboxPatch((15, 4.5), 4, 1.5, 
                            boxstyle="round,pad=0.3", 
                            facecolor=iam_color, 
                            edgecolor='green', linewidth=1.5)
    ax.add_patch(iam_box)
    ax.text(17, 5.5, 'IAM Roles', 
            ha='center', va='center', fontsize=11, fontweight='bold')
    ax.text(17, 5, 'Cluster Role | Node Role', 
            ha='center', va='center', fontsize=9)
    
    # AWS Services
    aws_box = FancyBboxPatch((1, 1.5), 18, 2, 
                            boxstyle="round,pad=0.3", 
                            facecolor=aws_color, 
                            edgecolor='yellow', linewidth=1.5)
    ax.add_patch(aws_box)
    ax.text(10, 2.8, 'AWS Services', 
            ha='center', va='center', fontsize=11, fontweight='bold')
    ax.text(5, 2.2, 'CloudWatch\nLogs & Metrics', 
            ha='center', va='center', fontsize=9)
    ax.text(10, 2.2, 'S3 Bucket\n(Terraform State)', 
            ha='center', va='center', fontsize=9)
    ax.text(15, 2.2, 'Route53\n(Optional)', 
            ha='center', va='center', fontsize=9)
    
    # Arrows
    # Internet to IGW
    arrow_igw = FancyArrowPatch((10, 12.5), (10, 12.3), 
                               arrowstyle='->', lw=2, color='black')
    ax.add_patch(arrow_igw)
    
    # IGW to NATs
    arrow_nat1 = FancyArrowPatch((9.5, 11.5), (2.35, 9.2), 
                                arrowstyle='->', lw=1.5, color='blue', alpha=0.6)
    ax.add_patch(arrow_nat1)
    arrow_nat2 = FancyArrowPatch((10.5, 11.5), (8.6, 9.2), 
                                arrowstyle='->', lw=1.5, color='blue', alpha=0.6)
    ax.add_patch(arrow_nat2)
    arrow_nat3 = FancyArrowPatch((10.5, 11.5), (14.85, 9.2), 
                                arrowstyle='->', lw=1.5, color='blue', alpha=0.6)
    ax.add_patch(arrow_nat3)
    
    # NATs to Nodes
    arrow_node1 = FancyArrowPatch((2.35, 9), (2.35, 8.2), 
                                  arrowstyle='->', lw=1.5, color='green')
    ax.add_patch(arrow_node1)
    arrow_node2 = FancyArrowPatch((8.6, 9), (8.6, 8.2), 
                                  arrowstyle='->', lw=1.5, color='green')
    ax.add_patch(arrow_node2)
    arrow_node3 = FancyArrowPatch((14.85, 9), (14.85, 8.2), 
                                  arrowstyle='->', lw=1.5, color='green')
    ax.add_patch(arrow_node3)
    
    # Nodes to EKS
    arrow_eks1 = FancyArrowPatch((2.35, 7.5), (7, 5.5), 
                                arrowstyle='->', lw=2, color='red')
    ax.add_patch(arrow_eks1)
    arrow_eks2 = FancyArrowPatch((8.6, 7.5), (10, 6), 
                                arrowstyle='->', lw=2, color='red')
    ax.add_patch(arrow_eks2)
    arrow_eks3 = FancyArrowPatch((14.85, 7.5), (13, 5.5), 
                                arrowstyle='->', lw=2, color='red')
    ax.add_patch(arrow_eks3)
    
    # EKS to CloudWatch
    arrow_cw = FancyArrowPatch((6, 5), (5, 2.5), 
                              arrowstyle='->', lw=1.5, color='purple', alpha=0.7)
    ax.add_patch(arrow_cw)
    
    # Nodes to CloudWatch
    arrow_cw1 = FancyArrowPatch((1.5, 7.5), (2, 2.5), 
                               arrowstyle='->', lw=1, color='purple', alpha=0.5, linestyle='--')
    ax.add_patch(arrow_cw1)
    
    plt.tight_layout()
    plt.savefig('architecture-diagram.png', dpi=300, bbox_inches='tight', facecolor='white')
    print("[SUCCESS] Diagram saved as: architecture-diagram.png")

if __name__ == "__main__":
    try:
        print("Generating AWS EKS Architecture Diagram...")
        create_aws_diagram()
        print("[SUCCESS] Diagram generated: architecture-diagram.png")
    except ImportError as e:
        print(f"[ERROR] Missing library: {e}")
        print("\nInstall required libraries:")
        print("  pip install matplotlib networkx pillow")
    except Exception as e:
        print(f"[ERROR] Error: {e}")
        import traceback
        traceback.print_exc()

