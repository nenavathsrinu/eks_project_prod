variable "cluster_name" {
  description = "Name of the EKS cluster"
  type        = string
}

variable "cluster_version" {
  description = "Kubernetes version"
  type        = string
}

variable "subnet_ids" {
  description = "List of subnet IDs"
  type        = list(string)
}

variable "node_security_group_id" {
  description = "Security group ID for nodes"
  type        = string
}

variable "node_role_arn" {
  description = "IAM role ARN for nodes"
  type        = string
}

variable "node_groups" {
  description = "Map of node group configurations"
  type = map(object({
    instance_types = list(string)
    capacity_type  = string
    min_size       = number
    max_size       = number
    desired_size   = number
    disk_size      = number
    ami_type       = string
  }))
}

variable "ssh_key_name" {
  description = "SSH key name for node access"
  type        = string
  default     = null
}

variable "remote_access_security_group_ids" {
  description = "Security group IDs for remote access"
  type        = list(string)
  default     = []
}

variable "environment" {
  description = "Environment name"
  type        = string
}

variable "project_name" {
  description = "Project name"
  type        = string
}



