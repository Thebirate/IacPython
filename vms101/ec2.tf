data "aws_ami" "al2023" {
  most_recent = true
  owners      = ["amazon"]
  filter { 
        name = "name" 
        values = ["al2023-ami-*-x86_64"] 
        }

  filter {
     name = "virtualization-type" 
     values = ["hvm"] 
     }

}


resource "aws_instance" "web" {
  ami                         = data.aws_ami.al2023.id
  instance_type               = var.instance_type
  subnet_id                   = aws_subnet.public.id
  vpc_security_group_ids      = [aws_security_group.web_sg.id]
  key_name                    = var.key_name
  associate_public_ip_address = true

  user_data = <<-EOF
    #!/bin/bash
    dnf -y update
    dnf -y install nginx
    echo "<h1>Hello from public EC2</h1>" > /usr/share/nginx/html/index.html
    systemctl enable nginx && systemctl start nginx
  EOF

  tags = { Name = "public-ec2" }
}
