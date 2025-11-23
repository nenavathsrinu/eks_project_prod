# EKS Node Groups
resource "aws_eks_node_group" "main" {
  for_each = var.node_groups

  cluster_name    = var.cluster_name
  node_group_name = "${var.cluster_name}-${each.key}"
  node_role_arn   = var.node_role_arn
  subnet_ids      = var.subnet_ids
  version         = var.cluster_version

  ami_type       = each.value.ami_type
  capacity_type  = each.value.capacity_type
  instance_types = each.value.instance_types
  disk_size      = each.value.disk_size

  scaling_config {
    desired_size = each.value.desired_size
    max_size     = each.value.max_size
    min_size     = each.value.min_size
  }

  remote_access {
    ec2_ssh_key               = var.ssh_key_name
    source_security_group_ids = var.remote_access_security_group_ids
  }

  update_config {
    max_unavailable = 1
  }

  labels = {
    Environment = var.environment
    NodeGroup   = each.key
  }

  tags = {
    Name        = "${var.cluster_name}-${each.key}"
    Environment = var.environment
    Project     = var.project_name
  }

  depends_on = [
    var.node_role_arn
  ]
}



