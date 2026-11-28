terraform {
  required_version = ">= 1.5, < 2.0"

  required_providers {
    kubernetes = {
      source  = "hashicorp/kubernetes"
      version = "~> 2.36"
    }
  }
}

variable "kubeconfig_path" {
  type        = string
  description = "Caminho do kubeconfig do cluster."
  default     = "~/.kube/config"
}

variable "kube_context" {
  type        = string
  description = "Contexto Kubernetes usado no deploy."
}

variable "image" {
  type        = string
  description = "Imagem versionada do TaskFlow."
  default     = "ghcr.io/aznom8687/taskflow-devops:v0.5"
}

provider "kubernetes" {
  config_path    = pathexpand(var.kubeconfig_path)
  config_context = var.kube_context
}

locals {
  deployment = yamldecode(file("${path.module}/../k8s/deployment.yaml"))
  pod_spec   = local.deployment.spec.template.spec
}

resource "kubernetes_manifest" "deployment" {
  manifest = merge(local.deployment, {
    spec = merge(local.deployment.spec, {
      template = merge(local.deployment.spec.template, {
        spec = merge(local.pod_spec, {
          containers = [for container in local.pod_spec.containers :
            container.name == "api" ? merge(container, { image = var.image }) : container
          ]
        })
      })
    })
  })
}

resource "kubernetes_manifest" "service" {
  manifest = yamldecode(file("${path.module}/../k8s/service.yaml"))
}

output "service_name" {
  value = kubernetes_manifest.service.object.metadata.name
}
