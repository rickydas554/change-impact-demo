terraform {
  required_version = ">= 1.6.0"
}

resource "aws_vpc" "demo_vpc" {
  cidr_block = var.vpc_cidr
  tags = {
    Name = "change-impact-demo-vpc"
  }
}

resource "aws_subnet" "private_app" {
  vpc_id     = aws_vpc.demo_vpc.id
  cidr_block = var.private_subnet_cidr
  tags = {
    Name = "change-impact-demo-private"
  }
}

resource "aws_security_group" "app_sg" {
  name        = "change-impact-demo-sg"
  description = "Allow internal VPC traffic to application"
  vpc_id      = aws_vpc.demo_vpc.id

  ingress {
    from_port   = 8000
    to_port     = 8000
    protocol    = "tcp"
    cidr_blocks = [var.vpc_cidr]
  }
}

resource "aws_iam_role" "app_role" {
  name = "change-impact-demo-role"
  assume_role_policy = jsonencode({
    Version = "2012-10-17"
    Statement = [{
      Action    = "sts:AssumeRole"
      Effect    = "Allow"
      Principal = { Service = "ecs-tasks.amazonaws.com" }
    }]
  })
}
resource "azurerm_network_security_rule" "test_postgres_private" {
  name                        = "test-postgres-private"
  priority                    = 121
  direction                   = "Inbound"
  access                      = "Allow"
  protocol                    = "Tcp"
  source_port_range           = "*"
  destination_port_range      = "5432"
  source_address_prefix       = "10.20.0.0/16"
  destination_address_prefix  = "10.20.0.0/16"
  resource_group_name         = "change-impact-demo"
  network_security_group_name = "demo-db"
}
