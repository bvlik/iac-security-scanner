resource "aws_s3_bucket" "data" {
  bucket = "my-private-data"
}

resource "aws_s3_bucket_public_access_block" "data" {
  bucket                  = aws_s3_bucket.data.id
  block_public_acls       = true
  block_public_policy     = true
  ignore_public_acls      = true
  restrict_public_buckets = true
}

resource "aws_security_group" "web" {
  ingress {
    from_port   = 443
    to_port     = 443
    protocol    = "tcp"
    cidr_blocks = ["10.0.0.0/8"]
  }
}

resource "aws_ebs_volume" "vol" {
  availability_zone = "eu-west-1a"
  size              = 20
  encrypted         = true
}

resource "aws_db_instance" "db" {
  engine   = "postgres"
  username = "admin"
  password = var.db_password
}
