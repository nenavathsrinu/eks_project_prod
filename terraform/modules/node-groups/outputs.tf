output "node_groups" {
  description = "Map of EKS node groups"
  value = {
    for k, v in aws_eks_node_group.main : k => {
      id           = v.id
      arn          = v.arn
      status       = v.status
      node_group_name = v.node_group_name
    }
  }
}



