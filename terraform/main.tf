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

# Fault injection: a replacement during a later rollout has no retained recovery point.
resource "aws_db_instance" "orders" {
  identifier                 = "change-impact-orders"
  engine                     = "postgres"
  instance_class             = "db.t3.small"
  allocated_storage          = 20
  username                   = "app_user"
  password                   = var.db_password
  skip_final_snapshot        = true
  backup_retention_period    = 0
  deletion_protection        = false
  storage_encrypted          = true
  publicly_accessible        = false
}

variable "db_password" {
  type      = string
  sensitive = true
}
