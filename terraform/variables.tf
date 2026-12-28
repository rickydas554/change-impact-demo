variable "vpc_cidr" {
  type        = string
  default     = "10.0.0.0/16"
  description = "VPC CIDR block"}
}

variable "private_subnet_cidr" {
  type        = string
  default     = "10.0.1.0/24"
  description = "Private application subnet CIDR"
}
variable "azure_deployer_principal_id" {
  description = "Principal receiving the deployment role assignment."
  type        = string
}
