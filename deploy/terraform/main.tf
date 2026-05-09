terraform {
  required_version = ">= 1.5.0"
}

variable "project_name" {
  default = "autotwinr"
}

output "deployment_note" {
  value = "Terraform starter placeholder for cloud registry, compute and monitoring resources."
}
