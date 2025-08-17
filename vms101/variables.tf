variable "region"    { 
            type = string  
        default = "us-west-2" 
        }

variable "az"                {
     type = string  
     default = "us-west-2a"
      }

variable "vpc_cidr"          { 
    type = string 
     default = "10.0.0.0/16" 
     }

variable "public_subnet_cidr"{ 
    type = string  
    default = "10.0.1.0/24" 
    }
variable "private_subnet_cidr"{ 
    type = string 
    default = "10.0.2.0/24" 
    }

variable "key_name" {
  description = "Existing EC2 key pair name"
  type        = string
}

variable "allowed_ssh_cidr" {
  description = "Your IP in CIDR (e.g. 203.0.113.5/32)"
  type        = string
  default     = "0.0.0.0/0" # tighten in real use
}

variable "instance_type" {
  type    = string
  default = "t2.micro" # or t3.micro
}

# If you later want NAT, flip this to true and add a NAT gateway/instance block.
variable "enable_nat" { 
    type = bool 
    default = false 
    }
