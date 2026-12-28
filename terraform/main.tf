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
resource "aws_iam_role" "change_impact_demo_workload" {
  name = "change-impact-demo-workload"
  assume_role_policy = jsonencode({
    Version = "2012-10-17"
    Statement = [{
      Effect = "Allow"
      Principal = {
        Federated = "arn:aws:iam::123456789012:oidc-provider/oidc.eks.us-east-1.amazonaws.com/id/EXAMPLE"
      }
      Action = "sts:AssumeRoleWithWebIdentity"
      Condition = {
        StringEquals = {
          "oidc.eks.us-east-1.amazonaws.com/id/EXAMPLE:aud" = "sts.amazonaws.com"
          "oidc.eks.us-east-1.amazonaws.com/id/EXAMPLE:sub" = "system:serviceaccount:default:change-impact-demo-api"
        }
      }
    }]
  })
}

resource "aws_iam_role_policy" "change_impact_demo_artifacts" {
  name = "change-impact-demo-artifacts"
  role = aws_iam_role.change_impact_demo_workload.id
  policy = jsonencode({
    Statement = [{
      Effect   = "Allow"
      Action   = ["s3:GetObject"]
      Resource = "arn:aws:s3:::change-impact-demo-artifacts/*"
    }]
  })
}
