<p align="center"><a href="https://www.oracle.com/cloud/"><img src="assets/cloud-header.svg" width="330" alt="Oracle Cloud Infrastructure community project"></a></p>

<h1 align="center">Awesome Oracle Cloud Infrastructure</h1>

<p align="center">
  <a href="https://awesome.re"><img src="https://awesome.re/badge.svg" alt="Awesome"></a>
  <a href="https://www.oracle.com/cloud/"><img src="https://img.shields.io/badge/Oracle%20Cloud-powered-C74634.svg" alt="Oracle Cloud powered"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-CC0%201.0-white.svg" alt="CC0 1.0"></a>
  <a href="https://github.com/luisfalcao/awesome-oci/pulls"><img src="https://img.shields.io/badge/PRs-welcome-brightgreen.svg" alt="PRs welcome"></a>
  <a href="https://github.com/luisfalcao/awesome-oci/actions/workflows/links.yml"><img src="https://github.com/luisfalcao/awesome-oci/actions/workflows/links.yml/badge.svg" alt="Build status"></a>
</p>

<p align="center">Uma curadoria de ferramentas, SDKs, projetos open source, arquiteturas e recursos de aprendizado para Oracle Cloud Infrastructure (OCI).</p>

<p align="center"><a href="README.md">English</a> | Português (Brasil)</p>

> Projeto comunitário independente, mantido em caráter pessoal. Não representa uma publicação oficial da Oracle.

## 📑 Índice

- [🚀 Primeiros Passos](#getting-started)
- [🏛️ Arquitetura e Landing Zones](#architecture-landing-zones)
- [💻 Ferramentas de Linha de Comando](#command-line-tools)
- [🧩 SDKs e APIs](#sdks-apis)
- [⚙️ Infraestrutura como Código](#infrastructure-as-code)
- [🖥️ Compute e ARM64](#compute-arm64)
- [🌐 Redes](#networking)
- [🔐 Identidade e Controle de Acesso](#identity-access-management)
- [🛡️ Segurança e Conformidade](#security-compliance)
- [📜 Certificados e PKI](#certificates-pki)
- [💾 Armazenamento e Backup](#storage-backup)
- [🗄️ Bancos de Dados](#databases)
- [🐳 Containers e Kubernetes](#containers-kubernetes)
- [⚡ Serverless e Integração](#serverless-integration)
- [🔄 DevOps e Automação](#devops-automation)
- [📊 Monitoramento e Observabilidade](#monitoring-observability)
- [🧠 Dados e Aprendizado de Máquina](#data-machine-learning)
- [💰 FinOps e Gerenciamento de Custos](#finops-cost-management)
- [☁️ Free Tier e Always Free](#free-tier-always-free)
- [🔗 Multicloud e Nuvem Híbrida](#multicloud-hybrid-cloud)
- [♻️ Migração e Recuperação de Desastres](#migration-disaster-recovery)
- [🐧 Oracle Linux](#oracle-linux)
- [📚 Documentação e Recursos](#documentation-resources)
- [🎓 Treinamentos e Certificações](#training-certifications)
- [📝 Blogs Técnicos](#technical-blogs)
- [🎬 Canais do YouTube](#youtube-channels)
- [🧪 Laboratórios e Tutoriais Práticos](#hands-on-labs)
- [📺 Vídeos e Playlists Selecionados](#selected-videos)
- [🎙️ Podcasts](#podcasts)
- [👥 Comunidade e Eventos](#community-events)
- [🛠️ Exemplos Práticos](#practical-examples)
- [🤝 Contribuições](#contributing)
- [👤 Mantenedor](#maintainer)
- [📄 Licença](#license)

<a name="getting-started"></a>

## 🚀 Primeiros Passos

- [OCI Documentation](https://docs.oracle.com/en-us/iaas/Content/) - Catálogo de serviços e guias técnicos.
- [OCI Console](https://cloud.oracle.com/) - Gerencie recursos pelo navegador.
- [OCI Concepts](https://docs.oracle.com/iaas/Content/GSG/Concepts/baremetalintro.htm) - Conheça tenancies, compartimentos, regiões e domínios de disponibilidade.

<a name="architecture-landing-zones"></a>

## 🏛️ Arquitetura e Landing Zones

- [Oracle Architecture Center](https://docs.oracle.com/solutions/) - Arquiteturas de referência e guias de implementação.
- [OCI Baseline Landing Zone](https://github.com/oracle-quickstart/oci-enterprise-scale-baseline-landing-zone) - Fundação empresarial para governança, redes e segurança.
- [Oracle Quickstarts](https://github.com/oracle-quickstart) - Modelos reutilizáveis de implantação.
- [OCI Architecture Diagram Toolkits](https://docs.oracle.com/en-us/iaas/Content/General/Reference/graphicsfordiagrams.htm) - Baixe ícones e modelos de arquitetura OCI para PowerPoint, draw.io e Visio.
- [OCI Core Landing Zone](https://github.com/oci-landing-zones/terraform-oci-core-landingzone) - Implementação de referência Terraform para uma fundação de nuvem governada.
- [OCI Networking Modules](https://github.com/oci-landing-zones/terraform-oci-modules-networking) - Módulos Terraform reutilizáveis para arquiteturas de rede.
- [diagrams.net (draw.io)](https://github.com/jgraph/drawio) - Editor open source de diagramas compatível com os toolkits OCI.

<a name="command-line-tools"></a>

## 💻 Ferramentas de Linha de Comando

- [OCI CLI](https://github.com/oracle/oci-cli) - Cliente oficial de linha de comando.
- [CLI Guide](https://docs.oracle.com/en-us/iaas/Content/API/SDKDocs/cliusing.htm) - Sintaxe, exemplos e configuração.
- [Developer Resources](https://docs.oracle.com/iaas/Content/devtoolshome.htm) - Cloud Shell e ferramentas de desenvolvimento.
- [OCI Modules for PowerShell](https://github.com/oracle/oci-powershell-modules) - Cmdlets PowerShell para operações na nuvem.
- [OCI Utilities](https://github.com/oracle/oci-utils) - Metadados de instância, inspeção de rede e gerenciamento de volumes e interfaces no Oracle Linux.

<a name="sdks-apis"></a>

## 🧩 SDKs e APIs

- [OCI SDKs](https://docs.oracle.com/en-us/iaas/Content/API/Concepts/sdks.htm) - Kits de desenvolvimento suportados.
- [REST API Reference](https://docs.oracle.com/en-us/iaas/api/) - Operações de APIs e parâmetros.
- [Python SDK](https://github.com/oracle/oci-python-sdk) - SDK para aplicações python.
- [Java SDK](https://github.com/oracle/oci-java-sdk) - SDK para aplicações java.
- [Go SDK](https://github.com/oracle/oci-go-sdk) - SDK para aplicações go.
- [Typescript SDK](https://github.com/oracle/oci-typescript-sdk) - SDK para aplicações typescript.
- [.NET SDK](https://github.com/oracle/oci-dotnet-sdk) - SDK para aplicações .NET.
- [Ruby SDK](https://github.com/oracle/oci-ruby-sdk) - SDK para aplicações ruby.

<a name="infrastructure-as-code"></a>

## ⚙️ Infraestrutura como Código

- [OCI Terraform Provider](https://github.com/oracle/terraform-provider-oci) - Gerencie recursos OCI declarativamente.
- [Terraform Provider Reference](https://docs.oracle.com/en-us/iaas/tools/terraform-provider-oci/latest/) - Documentação de recursos e fontes de dados.
- [Resource Manager](https://docs.oracle.com/iaas/Content/ResourceManager/home.htm) - Stacks e jobs Terraform gerenciados.
- [Oracle Terraform Modules](https://github.com/oracle-terraform-modules) - Módulos reutilizáveis de infraestrutura OCI.
- [OpenTofu](https://opentofu.org/) - Motor de infraestrutura como código; confira a compatibilidade do provider.
- [Packer Oracle Builder](https://developer.hashicorp.com/packer/integrations/hashicorp/oracle/latest/components/builder/oci) - Crie imagens reutilizáveis de máquinas OCI com HashiCorp Packer.
- [Terraform examples: VCN (ORACLE-BASE)](https://oracle-base.com/articles/misc/terraform-oci-vcn) - Tutorial independente de provisionamento de rede virtual.

<a name="compute-arm64"></a>

## 🖥️ Compute e ARM64

- [Compute](https://docs.oracle.com/iaas/Content/Compute/home.htm) - VMs, bare metal, imagens e ciclo de vida.
- [OCI Compute](https://www.oracle.com/cloud/compute/) - Ofertas de compute, shapes flexíveis e arquiteturas.
- [Arm-Based Compute](https://docs.oracle.com/en-us/iaas/Content/Compute/References/arm.htm) - Considerações de compatibilidade e operação de instâncias Arm.

<a name="networking"></a>

## 🌐 Redes

- [Virtual Cloud Networks](https://docs.oracle.com/iaas/Content/Network/Concepts/landing.htm) - VCNs, rotas, gateways e conectividade.
- [DNS](https://docs.oracle.com/iaas/Content/DNS/home.htm) - Zonas DNS e gerenciamento de tráfego.
- [FastConnect](https://docs.oracle.com/iaas/Content/Network/Concepts/fastconnect.htm) - Conectividade privada com a OCI.
- [Load Balancer](https://docs.oracle.com/iaas/Content/Balance/home.htm) - Balanceamento de aplicações.
- [Network Load Balancer](https://docs.oracle.com/iaas/Content/NetworkLoadBalancer/home.htm) - Balanceamento na camada de rede.

<a name="identity-access-management"></a>

## 🔐 Identidade e Controle de Acesso

- [IAM with Identity Domains](https://docs.oracle.com/iaas/Content/Identity/home.htm) - Usuários, grupos, federação e políticas de acesso.
- [IAM without Identity Domains](https://docs.oracle.com/iaas/Content/Identity/home1.htm) - Referência para tenancies sem domínios de identidade.
- [Audit](https://docs.oracle.com/iaas/Content/Audit/home.htm) - Consulte atividades de APIs da nuvem.

<a name="security-compliance"></a>

## 🛡️ Segurança e Conformidade

- [OCI Security Guide](https://docs.oracle.com/iaas/Content/Security/Concepts/security.htm) - Orientações de segurança para workloads OCI.
- [Cloud Guard](https://docs.oracle.com/iaas/Content/cloud-guard/home.htm) - Detecte riscos de configuração e atividade.
- [Bastion](https://docs.oracle.com/iaas/Content/Bastion/home.htm) - Acesso temporário a recursos privados.
- [Vault](https://docs.oracle.com/iaas/Content/KeyManagement/home.htm) - Gerenciamento de chaves criptográficas.
- [Secret Management](https://docs.oracle.com/iaas/Content/secret-management/home.htm) - Armazene e gerencie segredos.
- [Vulnerability Scanning](https://docs.oracle.com/iaas/Content/scanning/home.htm) - Identifique vulnerabilidades nos workloads suportados.
- [Web Application Firewall](https://docs.oracle.com/iaas/Content/WAF/home.htm) - Proteja endpoints de aplicações web.
- [Network Firewall](https://docs.oracle.com/iaas/Content/network-firewall/home.htm) - Inspecione e controle tráfego de rede.
- [Data Safe](https://docs.oracle.com/iaas/data-safe/index.html) - Segurança e avaliação de riscos de bancos.
- [Cloud Custodian for OCI (Beta)](https://cloudcustodian.io/docs/oci/gettingstarted.html) - Políticas como código para auditoria e gerenciamento; revise o suporte e as ações antes de executar.
- [OCI Security Scripts](https://github.com/nvsaigeetham/oci-security-scripts) - Scripts Python comunitários para relatórios de IAM, Cloud Guard e redes; revise antes de executar.

<a name="certificates-pki"></a>

## 📜 Certificados e PKI

- [OCI Certificates](https://docs.oracle.com/iaas/Content/certificates/home.htm) - Autoridades certificadoras, certificados e ciclo de vida.

<a name="storage-backup"></a>

## 💾 Armazenamento e Backup

- [Object Storage](https://docs.oracle.com/iaas/Content/Object/home.htm) - Armazenamento de objetos e políticas de ciclo de vida.
- [Block Volume](https://docs.oracle.com/iaas/Content/Block/home.htm) - Volumes persistentes, snapshots e backups.
- [File Storage](https://docs.oracle.com/iaas/Content/File/home.htm) - Sistemas de arquivos compartilhados gerenciados.
- [Archive Storage](https://docs.oracle.com/iaas/Content/Archive/home.htm) - Armazenamento de longo prazo para dados pouco acessados.
- [rclone: Oracle Object Storage](https://rclone.org/oracleobjectstorage/) - Ferramenta open source de transferência e sincronização com backend OCI nativo.
- [rclone migration workshop](https://docs.oracle.com/en/learn/migrate-data-to-oci-object-storage/index.html) - Guia prático para migrar dados para o Object Storage.

<a name="databases"></a>

## 🗄️ Bancos de Dados

- [Autonomous AI Database](https://docs.oracle.com/en/cloud/paas/autonomous-database/serverless/index.html) - Workloads de banco autônomo gerenciado.
- [Base Database Service](https://docs.oracle.com/en/cloud/paas/base-database/index.html) - Oracle Database na OCI.
- [MySQL HeatWave](https://docs.oracle.com/iaas/mysql-database/home.htm) - MySQL gerenciado e analytics HeatWave.
- [OCI Database with PostgreSQL](https://docs.oracle.com/iaas/Content/postgresql/home.htm) - Serviço PostgreSQL gerenciado.
- [NoSQL Database](https://docs.oracle.com/en/cloud/paas/nosql-cloud/index.html) - Banco NoSQL gerenciado.
- [OCI Cache](https://docs.oracle.com/iaas/Content/ocicache/home.htm) - Cache em memória gerenciado.
- [Search with OpenSearch](https://docs.oracle.com/iaas/Content/search-opensearch/home.htm) - Busca e analytics gerenciados.
- [Oracle Multi-Cloud DB Report](https://github.com/svilmune/ora-multiclouddbreport) - Inventário e relatórios de capacidade de bancos OCI por serviço e região, mantidos pela comunidade.

<a name="containers-kubernetes"></a>

## 🐳 Containers e Kubernetes

- [OCI Kubernetes Engine (OKE)](https://docs.oracle.com/iaas/Content/ContEng/home.htm) - Clusters Kubernetes gerenciados.
- [Terraform OCI OKE](https://github.com/oracle-terraform-modules/terraform-oci-oke) - Módulo Terraform para clusters e infraestrutura auxiliar.
- [Container Registry](https://docs.oracle.com/iaas/Content/Registry/home.htm) - Armazene e distribua imagens de contêiner.
- [Container Instances](https://docs.oracle.com/iaas/Content/container-instances/home.htm) - Execute contêineres sem gerenciar servidores.
- [Karpenter Provider OCI](https://github.com/oracle/karpenter-provider-oci) - Provisionamento automático e consolidação de nós OKE; confira a compatibilidade de versões do Kubernetes.
- [OCI Cloud Controller Manager](https://github.com/oracle/oci-cloud-controller-manager) - Integrações de nuvem para Kubernetes na OCI.
- [OCI Secrets Store CSI Driver Provider](https://github.com/oracle/oci-secrets-store-csi-driver-provider) - Monte segredos do OCI Vault em workloads Kubernetes.
- [OCI Container Instances Examples](https://github.com/oracle-devrel/oci-container-instances-examples) - Exemplos de implantação de containers sem gerenciar VMs.

<a name="serverless-integration"></a>

## ⚡ Serverless e Integração

- [Functions](https://docs.oracle.com/iaas/Content/Functions/home.htm) - Funções gerenciadas orientadas a eventos.
- [API Gateway](https://docs.oracle.com/iaas/Content/APIGateway/home.htm) - Publique e controle endpoints de APIs.
- [Events](https://docs.oracle.com/iaas/Content/Events/home.htm) - Reaja a alterações de recursos OCI.
- [Queue](https://docs.oracle.com/iaas/Content/queue/home.htm) - Desacople aplicações com mensagens assíncronas.
- [Streaming](https://docs.oracle.com/iaas/Content/Streaming/home.htm) - Pipelines de dados em streaming.
- [GoldenGate](https://docs.oracle.com/en/cloud/paas/goldengate-service/index.html) - Integração e replicação de dados em tempo real.
- [Oracle APEX](https://docs.oracle.com/en/database/oracle/apex/index.html) - Desenvolvimento de aplicações low-code.
- [OCI Serverless Examples](https://github.com/oracle-devrel/oci-serverless) - Arquiteturas e exemplos de código com Functions, API Gateway, Events e Queue.
- [Oracle Functions Samples](https://github.com/oracle-samples/oracle-functions-samples) - Exemplos de implementação de funções para desenvolvedores.

<a name="devops-automation"></a>

## 🔄 DevOps e Automação

- [OCI DevOps](https://docs.oracle.com/iaas/Content/devops/using/home.htm) - Pipelines de build e deploy gerenciados.
- [OCI Ansible Collection](https://github.com/oracle/oci-ansible-collection) - Módulos Ansible para provisionamento e operação.
- [Oracle Developer DevOps](https://www.oracle.com/developer/devops/) - Integrações com ferramentas de automação e entrega.
- [Pulumi OCI](https://www.pulumi.com/registry/packages/oci/) - Provisionamento de infraestrutura por linguagens de programação (comunidade).
- [OCI DevOps Examples](https://github.com/oracle-devrel/oci-devops-examples) - Exemplos práticos de pipelines de build, deploy e CI/CD.
- [OCI Infrastructure Automation Scripts](https://github.com/oracle-devrel/oci-infra-automation-scripts) - Scripts reutilizáveis para tarefas de infraestrutura; verifique requisitos e permissões antes de executar.
- [floci-oci](https://github.com/floci-io/floci-oci) - Emulador OCI comunitário para desenvolvimento e testes locais; verifique as APIs suportadas.

<a name="monitoring-observability"></a>

## 📊 Monitoramento e Observabilidade

- [Monitoring](https://docs.oracle.com/iaas/Content/Monitoring/home.htm) - Métricas, consultas e alarmes.
- [Logging](https://docs.oracle.com/iaas/Content/Logging/home.htm) - Centralize logs de serviços e aplicações.
- [Log Analytics](https://docs.oracle.com/iaas/log-analytics/home.htm) - Explore e correlacione dados de logs.
- [Application Performance Monitoring](https://docs.oracle.com/iaas/application-performance-monitoring/home.htm) - Rastreie desempenho de aplicações.
- [Notifications](https://docs.oracle.com/iaas/Content/Notification/home.htm) - Entregue notificações de eventos e alarmes.
- [OCI Grafana Metrics](https://github.com/oracle/oci-grafana-metrics) - Fonte de dados Grafana para métricas do OCI Monitoring.
- [OCI Grafana Logs](https://github.com/oracle/oci-grafana-logs) - Fonte de dados Grafana para OCI Logging; confira a compatibilidade do plugin.
- [ShowOCI](https://github.com/oracle/oci-python-sdk/tree/master/examples/showoci) - Exemplo do SDK Python para inventário de recursos da tenancy e geração de relatórios.

<a name="data-machine-learning"></a>

## 🧠 Dados e Aprendizado de Máquina

- [Data Science](https://docs.oracle.com/iaas/Content/data-science/using/home.htm) - Crie e opere workloads de aprendizado de máquina.
- [Generative AI](https://docs.oracle.com/iaas/Content/generative-ai/home.htm) - Inferência de modelos generativos e recursos relacionados.
- [Analytics Cloud](https://docs.oracle.com/iaas/analytics-cloud/index.html) - Inteligência de negócios e visualização de dados.

<a name="finops-cost-management"></a>

## 💰 FinOps e Gerenciamento de Custos

- [OCI Pricing](https://www.oracle.com/cloud/pricing/) - Preços publicados e recursos para estimativa de custos.
- [Billing and Cost Management](https://docs.oracle.com/iaas/Content/Billing/home.htm) - Análise de custos, orçamentos e relatórios de uso.
- [Cloud Advisor](https://docs.oracle.com/iaas/Content/CloudAdvisor/home.htm) - Recomendações de otimização.
- [Compartment Quotas](https://docs.oracle.com/iaas/Content/Quotas/home.htm) - Controle a alocação de recursos por compartimento.
- [Tagging](https://docs.oracle.com/iaas/Content/Tagging/home.htm) - Organize recursos e atribua custos.
- [Usage Reports to ADW](https://github.com/oracle-samples/usage-reports-to-adw) - Carregue relatórios de custos e uso OCI em um banco para análise.

<a name="free-tier-always-free"></a>

## ☁️ Free Tier e Always Free

- [Oracle Cloud Free Tier](https://www.oracle.com/cloud/free/) - Ofertas introdutórias e elegibilidade atuais.
- [Always Free Resources](https://docs.oracle.com/en-us/iaas/Content/FreeTier/freetier_topic-Always_Free_Resources.htm) - Regras oficiais de elegibilidade, cotas e restrições regionais.
- [Awesome Oracle Cloud Free Tier](https://github.com/neitsab/awesome-oracle-cloud-free-tier) - Links comunitários para projetos Free Tier.

> Confira os limites vigentes, região de origem, capacidade e preços antes de provisionar. Alertas de orçamento não impedem cobranças.

<a name="multicloud-hybrid-cloud"></a>

## 🔗 Multicloud e Nuvem Híbrida

- [Interconnect for AWS](https://docs.oracle.com/iaas/Content/multicloud/interconnect-aws.htm) - Conectividade de rede entre nuvens.
- [Oracle AI Database@AWS](https://docs.oracle.com/iaas/Content/database-at-aws/oaaws.htm) - Serviços de banco Oracle integrados à AWS.
- [Dedicated Region](https://docs.oracle.com/iaas/Content/dedicated/dedicated-region/dedicated-region-overview.htm) - Regiões OCI dedicadas.
- [Compute Cloud@Customer](https://docs.oracle.com/iaas/compute-cloud-at-customer/ccc/home.htm) - Recursos de compute OCI no ambiente do cliente.

<a name="migration-disaster-recovery"></a>

## ♻️ Migração e Recuperação de Desastres

- [Oracle Cloud Migrations](https://docs.oracle.com/iaas/Content/cloud-migration/home.htm) - Planeje e execute migrações suportadas para OCI.
- [Database Migration](https://docs.oracle.com/iaas/database-migration/index.html) - Migre bancos de dados para a Oracle Cloud.
- [Full Stack Disaster Recovery](https://docs.oracle.com/iaas/disaster-recovery/index.html) - Orquestre a recuperação de stacks de aplicações.

<a name="oracle-linux"></a>

## 🐧 Oracle Linux

- [Oracle Linux](https://docs.oracle.com/iaas/oracle-linux/home.htm) - Documentação Oracle Linux para OCI.
- [OS Management Hub](https://docs.oracle.com/iaas/osmh/doc/home.htm) - Gerencie atualizações e software do sistema operacional.
- [Oracle Linux Yum Server](https://yum.oracle.com/) - Pacotes e informações de repositórios.

<a name="documentation-resources"></a>

## 📚 Documentação e Recursos

- [OCI Release Notes](https://docs.oracle.com/iaas/releasenotes/index.htm) - Anúncios e alterações recentes.
- [Oracle Open Source](https://github.com/oracle) - Repositórios públicos da Oracle.
- [Oracle Cloud Status](https://ocistatus.oraclecloud.com/) - Status público dos serviços e incidentes.
- [Oracle for Developers](https://www.oracle.com/developer/) - Recursos para desenvolvedores, linguagens, projetos open source e orientações práticas.
- [Oracle Developer Relations](https://github.com/oracle-devrel) - Repositórios públicos, tutoriais e exemplos de código da equipe de relações com desenvolvedores.
- [Oracle University Labs](https://github.com/oracle-university-labs) - Materiais públicos de workshops e repositórios de treinamento.
- [OCI on GitHub Topics](https://github.com/topics/oracle-cloud-infrastructure) - Descubra projetos comunitários classificados com Oracle Cloud Infrastructure.

<a name="training-certifications"></a>

## 🎓 Treinamentos e Certificações

- [Oracle University](https://education.oracle.com/) - Catálogo oficial de aprendizado e certificações.
- [Oracle LiveLabs](https://livelabs.oracle.com/) - Workshops e atividades práticas.
- [Oracle Cloud Learning](https://www.oracle.com/education/) - Treinamento e desenvolvimento profissional.
- [OCI Foundations on Coursera](https://www.coursera.org/learn/oraclecloud-infrastructure-foundations/) - Curso introdutório estruturado da Oracle em plataforma de terceiros; confira as condições de acesso.
- [OCI Explorer (Eu Capacito)](https://www.eucapacito.com.br/cursos/oci-explorer-conheca-o-oracle-cloud/) - Introdução à Oracle Cloud em português.

<a name="technical-blogs"></a>

## 📝 Blogs Técnicos

- [Oracle Cloud Infrastructure Blog](https://blogs.oracle.com/cloud-infrastructure/) - Artigos de engenharia e anúncios sobre OCI.
- [Oracle Developers Blog](https://blogs.oracle.com/developers/) - Tutoriais e exemplos para desenvolvedores.
- [ORACLE-BASE: Create a Compute VM](https://oracle-base.com/articles/vm/oracle-cloud-infrastructure-oci-create-a-compute-vm) - Guia independente de Tim Hall para criar uma VM na OCI, passo a passo.
- [dbi services: OCI articles](https://www.dbi-services.com/blog/category/cloud/oci/) - Artigos independentes de engenharia sobre operações e infraestrutura OCI.
- [dbi services: Create a VM with the CLI](https://www.dbi-services.com/blog/creating-an-oci-vm-with-the-command-line/) - Exemplo prático de terceiros para provisionar compute pela CLI.

<a name="youtube-channels"></a>

## 🎬 Canais do YouTube

- [Oracle Developers](https://www.youtube.com/@OracleDevelopers) - Sessões, demonstrações e tutoriais técnicos.
- [Oracle Learning](https://www.youtube.com/@OracleLearning) - Vídeos de treinamento e demonstrações.
- [Oracle Brasil](https://www.youtube.com/channel/UCcrisHqLSdM4d9_CB260TYQ) - Eventos, entrevistas e conteúdo técnico em português.
- [freeCodeCamp.org](https://www.youtube.com/@freecodecamp) - Canal educacional independente com cursos de nuvem e programação.

<a name="hands-on-labs"></a>

## 🧪 Laboratórios e Tutoriais Práticos

Explore exercícios práticos antes de implantar workloads em produção. Verifique preços e permissões antes de criar recursos.

- [Create Your First Resources](https://docs.oracle.com/en-us/iaas/Content/GSG/Reference/tutorials.htm) - Primeiros passos guiados em uma tenancy OCI.
- [Create Your First Linux Compute Instance](https://docs.oracle.com/en/learn/first-oci-linux-instance/) - Provisionamento e conexão prática a uma VM.
- [Deploy Oracle Container Engine for Kubernetes](https://docs.oracle.com/en/learn/container_engine_kubernetes/) - Introdução guiada à implantação do OKE.
- [Developer Coaching On Demand](https://www.oracle.com/europe/cloud/events/developer-coaching/on-demand/) - Workshops técnicos gravados para desenvolvedores com demonstrações.
- [Oracle Cloud Best Practices by Use Case](https://www.oracle.com/cloud/oci-best-practices-guide/) - Orientações práticas organizadas por cenário.

<a name="selected-videos"></a>

## 📺 Vídeos e Playlists Selecionados

Curadoria por relevância técnica, valor prático e cobertura dos temas. Idioma, publicador e ano são indicados quando disponíveis. Gravações antigas podem mostrar interfaces, preços ou certificações desatualizados; consulte a documentação vigente antes de implantar.

### Fundamentos e certificações

- [What is Oracle Cloud Infrastructure?](https://www.youtube.com/watch?v=I2oQuBRNiHs) - EN | Oracle | 2025. Visão geral concisa da plataforma.
- [Day One and Beyond: Getting Started with OCI](https://www.youtube.com/watch?v=Nglv8S-Zo0o) - EN | Oracle Developers | 2025. Serviços essenciais, IAM, compute, redes e armazenamento.
- [Lab: Get Started with OCI Core Services](https://www.youtube.com/watch?v=AMHN6ZwfpUg) - EN | Oracle Learning | 2023. Laboratório guiado de serviços essenciais.
- [Oracle Foundations Associate Cloud Certification: Full Course](https://www.youtube.com/watch?v=si9tjcnxruU) - EN | freeCodeCamp / Andrew Brown | 2020. Curso independente e completo de fundamentos; objetivos de prova históricos.

### Arquitetura, redes e segurança

- [Day One and Beyond: Architecting Secure, Scalable Networking on OCI](https://www.youtube.com/watch?v=flkEo-IMSuk) - EN | Oracle Developers | 2026. Projete redes seguras e escaláveis.
- [Connecting Data Centers and Clouds](https://www.youtube.com/watch?v=s4A7C2pO7yc) - EN | Oracle Developers | 2026. Conectividade híbrida e redes multicloud.
- [Day One and Beyond: Intro to Oracle Cloud Security](https://www.youtube.com/watch?v=45dhb2Y7c8Q) - EN | Oracle Developers | 2026. Introdução à segurança na nuvem.

### Terraform, DevOps e Kubernetes

- [Using Terraform on OCI](https://www.youtube.com/watch?v=sODgWxrvhcI) - EN | Oracle Developers | 2022. Introdução à infraestrutura declarativa; use versões atuais do provider.
- [How to Create a VCN Using Terraform in OCI](https://www.youtube.com/watch?v=BFAhDkhfHes) - EN | Oracle Learning | 2023. Tutorial de provisionamento de rede virtual.
- [How to Interact with OCI, API and Terraform](https://www.youtube.com/watch?v=SHFNPrPhlR4) - EN | Oracle Developers | 2022. Sessão de APIs e Terraform voltada a DevOps.
- [What Is OCI Kubernetes Engine?](https://www.youtube.com/watch?v=vQn0qJXb-9s) - EN | Oracle | 2026. Visão geral do Kubernetes gerenciado na OCI.
- [Tips and Tricks to Secure Your Kubernetes Cluster](https://www.youtube.com/watch?v=4D9rszZUwjs) - EN | Oracle Developers | 2025. Sessão técnica sobre segurança de Kubernetes.

### Operações, FinOps e recuperação de desastres

- [Cost Analysis in Oracle Cloud](https://www.youtube.com/watch?v=xwbkeakEYRQ) - EN | Oracle Developers | 2024. Conceitos de acompanhamento de custos e orçamentos.
- [OCI Full Stack Disaster Recovery: June 2026 Office Hours](https://www.youtube.com/watch?v=VF1M0kRcTew) - EN | Oracle Developers | 2026. Sessão técnica sobre recuperação de desastres full stack.

### Conteúdo em português

- [Groundbreakers Tour: Criando um ambiente na OCI do zero](https://www.youtube.com/watch?v=jJ8ePEXSbk8) - PT-BR | Eduardo Claro / Oracle Brasil | 2020. Apresentação da comunidade sobre criação de ambiente OCI; tutorial histórico.
- [OCI in 5 (Brazil)](https://www.oracle.com/br/cloud/architecture-center/oci-in-5/) - Vídeos curtos sobre arquitetura e serviços no portal brasileiro da Oracle.
- [Oracle Developer Coaching Brasil](https://www.oracle.com/br/cloud/events/developer-coaching/) - Sessões gravadas e recursos gratuitos de coaching para desenvolvedores no portal brasileiro.

<a name="podcasts"></a>

## 🎙️ Podcasts

Entrevistas e conversas sobre nuvem, tecnologia e casos de uso reais.

- [Oracle Cast Brasil on YouTube](https://www.youtube.com/playlist?list=PL7r1itwElF_rgLzmd8i48-rZx7gcH_RCW) - PT-BR | Playlist de vídeos do podcast oficial brasileiro.
- [Oracle Cast Brasil on Spotify](https://open.spotify.com/show/6uOz6iyPKx08e4YIPdHwXR) - PT-BR | Ouça os episódios no Spotify.

<a name="community-events"></a>

## 👥 Comunidade e Eventos

- [Oracle Cloud Customer Connect](https://community.oracle.com/customerconnect/) - Discussões e recursos da comunidade.
- [Oracle Developer Community](https://community.oracle.com/) - Discussões técnicas e suporte entre pares.
- [Oracle Events](https://www.oracle.com/events/) - Conferências, webinars e workshops.
- [Oracle Developer Community Brazil](https://www.oracle.com/br/developer/community/) - Recursos da comunidade de desenvolvedores em português.

<a name="practical-examples"></a>

## 🛠️ Exemplos Práticos

- [OCI CLI](examples/oci-cli/README.md) - Consultas de inventário sem alterações.
- [Terraform](examples/terraform/README.md) - Consulta de regiões da OCI.
- [Ansible](examples/ansible/README.md) - Consulta de regiões com a collection OCI.

<a name="contributing"></a>

## 🤝 Contribuições

Contribuições são bem-vindas. Consulte as [diretrizes de contribuição](CONTRIBUTING.md) e o [código de conduta](CODE_OF_CONDUCT.md).

<a name="maintainer"></a>

## 👤 Mantenedor

**Luis Falcão** | Cloud Engineer & Developer | [@luisfalcao](https://github.com/luisfalcao)

<a name="license"></a>

## 📄 Licença

A curadoria e os exemplos originais estão disponíveis sob [CC0 1.0 Universal](LICENSE). Materiais externos mantêm suas próprias licenças e marcas.

---

<table width="100%">
  <tr>
    <td align="left">© 2026 <a href="mailto:luis.falcao@oracle.com">Luis Falcão</a></td>
    <td align="right">Agradecimento especial ao <a href="https://github.com/victorshinya">Victor Shinya</a> pela inspiração.</td>
  </tr>
</table>
