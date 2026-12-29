variable "vpc_cidr" {
  type        = string
  default     = "10.0.0.0/16"
  description = "VPC CIDR block"
}

variable "private_subnet_cidr" {
  type        = string
  default     = "10.0.1.0/24"
  description = "Private application subnet CIDR"
}

variable "eks_oidc_provider_arn" {
  type        = string
  description = "ARN of the EKS cluster OIDC provider"
}

variable "eks_oidc_issuer" {
  type        = string
  description = "Issuer URL for the EKS cluster OIDC provider"
}

variable "aws_account_id" {
  type        = string
  description = "AWS account that owns the catalog table"
}

variable "aws_region" {
  type        = string
  description = "AWS region containing the catalog table"
}
