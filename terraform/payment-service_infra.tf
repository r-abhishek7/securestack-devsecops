provider "aws" {
  region = "us-east-1"
}

resource "aws_s3_bucket" "payment_data" {
  bucket = "securestack-payment-public-bucket"
  acl    = "public-read"
}

resource "aws_security_group" "allow_all" {
  name        = "allow_all_traffic"
  description = "Insecure open security group"

  ingress {
    from_port   = 0
    to_port     = 65535
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
  }
}
