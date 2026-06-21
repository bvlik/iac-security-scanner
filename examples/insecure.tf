resource "aws_s3_bucket" "data" {
  bucket = "my-public-data"
  acl    = "public-read"
}

resource "aws_security_group" "web" {
  ingress {
    from_port   = 22
    to_port     = 22
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
  }
}

resource "aws_ebs_volume" "vol" {
  availability_zone = "eu-west-1a"
  size              = 20
  encrypted         = false
}

resource "aws_db_instance" "db" {
  engine   = "postgres"
  username = "admin"
  password = "SuperSecret123!"
}
