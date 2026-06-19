resource "aws_s3_bucket" "web-server-prod" {

  bucket = "web-server-rex"

  tags = {
    Environment = "dev"
    Owner       = "numa"
  }
}