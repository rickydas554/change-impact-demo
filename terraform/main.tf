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

resource "aws_iam_role" "catalog_api" {
  name = "change-impact-demo-catalog"
  assume_role_policy = jsonencode({
    Version = "2012-10-17"
    Statement = [{
      Effect = "Allow"
      Action = "sts:AssumeRoleWithWebIdentity"
      Principal = { Federated = var.eks_oidc_provider_arn }
      Condition = { StringEquals = {
        "${replace(var.eks_oidc_issuer, "https://", "")}:aud" = "sts.amazonaws.com"
        "${replace(var.eks_oidc_issuer, "https://", "")}:sub" = "system:serviceaccount:production:catalog-api"
      } }
    }]
  })
}

resource "aws_iam_role_policy" "catalog_read" {
  name = "catalog-read"
  role = aws_iam_role.catalog_api.id
  policy = jsonencode({
    Version = "2012-10-17"
    Statement = [{
      Effect   = "Allow"
      Action   = ["dynamodb:Scan"]
      Resource = "arn:aws:dynamodb:${var.aws_region}:${var.aws_account_id}:table/catalog-items-prod"
    }]
  })
}
