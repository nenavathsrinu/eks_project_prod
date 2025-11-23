output "cluster_role_arn" {
  description = "IAM role ARN for EKS cluster"
  value       = aws_iam_role.cluster.arn
}

output "node_role_arn" {
  description = "IAM role ARN for EKS nodes"
  value       = aws_iam_role.node.arn
}

output "cluster_role_name" {
  description = "IAM role name for EKS cluster"
  value       = aws_iam_role.cluster.name
}

output "node_role_name" {
  description = "IAM role name for EKS nodes"
  value       = aws_iam_role.node.name
}



