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

- [Oracle Architecture Center](https://docs.oracle.com/en/solutions/) - Arquiteturas de referência e guias de implementação.
- [OCI Baseline Landing Zone](https://github.com/oracle-quickstart/oci-enterprise-scale-baseline-landing-zone) - Fundação empresarial para governança, redes e segurança.
- [Oracle Quickstarts](https://github.com/oracle-quickstart) - Modelos reutilizáveis de implantação.

<a name="command-line-tools"></a>

## 💻 Ferramentas de Linha de Comando

- [OCI CLI](https://github.com/oracle/oci-cli) - Cliente oficial de linha de comando.
- [CLI Guide](https://docs.oracle.com/en-us/iaas/Content/API/SDKDocs/cliusing.htm) - Sintaxe, exemplos e configuração.
- [Developer Resources](https://docs.oracle.com/iaas/Content/devtoolshome.htm) - Cloud Shell e ferramentas de desenvolvimento.
- [OCI Modules for PowerShell](https://github.com/oracle/oci-powershell-modules) - Cmdlets PowerShell para operações na nuvem.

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

<a name="compute-arm64"></a>

## 🖥️ Compute e ARM64

- [Compute](https://docs.oracle.com/iaas/Content/Compute/home.htm) - VMs, bare metal, imagens e ciclo de vida.
- [OCI Compute](https://www.oracle.com/cloud/compute/) - Ofertas de compute, shapes flexíveis e arquiteturas.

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

<a name="certificates-pki"></a>

## 📜 Certificados e PKI

- [OCI Certificates](https://docs.oracle.com/iaas/Content/certificates/home.htm) - Autoridades certificadoras, certificados e ciclo de vida.

<a name="storage-backup"></a>

## 💾 Armazenamento e Backup

- [Object Storage](https://docs.oracle.com/iaas/Content/Object/home.htm) - Armazenamento de objetos e políticas de ciclo de vida.
- [Block Volume](https://docs.oracle.com/iaas/Content/Block/home.htm) - Volumes persistentes, snapshots e backups.
- [File Storage](https://docs.oracle.com/iaas/Content/File/home.htm) - Sistemas de arquivos compartilhados gerenciados.
- [Archive Storage](https://docs.oracle.com/iaas/Content/Archive/home.htm) - Armazenamento de longo prazo para dados pouco acessados.

<a name="databases"></a>

## 🗄️ Bancos de Dados

- [Autonomous AI Database](https://docs.oracle.com/en/cloud/paas/autonomous-database/serverless/index.html) - Workloads de banco autônomo gerenciado.
- [Base Database Service](https://docs.oracle.com/en/cloud/paas/base-database/index.html) - Oracle Database na OCI.
- [MySQL HeatWave](https://docs.oracle.com/iaas/mysql-database/home.htm) - MySQL gerenciado e analytics HeatWave.
- [OCI Database with PostgreSQL](https://docs.oracle.com/iaas/Content/postgresql/home.htm) - Serviço PostgreSQL gerenciado.
- [NoSQL Database](https://docs.oracle.com/en/cloud/paas/nosql-cloud/index.html) - Banco NoSQL gerenciado.
- [OCI Cache](https://docs.oracle.com/iaas/Content/ocicache/home.htm) - Cache em memória gerenciado.
- [Search with OpenSearch](https://docs.oracle.com/iaas/Content/search-opensearch/home.htm) - Busca e analytics gerenciados.

<a name="containers-kubernetes"></a>

## 🐳 Containers e Kubernetes

- [OCI Kubernetes Engine (OKE)](https://docs.oracle.com/iaas/Content/ContEng/home.htm) - Clusters Kubernetes gerenciados.
- [Terraform OCI OKE](https://github.com/oracle-terraform-modules/terraform-oci-oke) - Módulo Terraform para clusters e infraestrutura auxiliar.
- [Container Registry](https://docs.oracle.com/iaas/Content/Registry/home.htm) - Armazene e distribua imagens de contêiner.
- [Container Instances](https://docs.oracle.com/iaas/Content/container-instances/home.htm) - Execute contêineres sem gerenciar servidores.

<a name="serverless-integration"></a>

## ⚡ Serverless e Integração

- [Functions](https://docs.oracle.com/iaas/Content/Functions/home.htm) - Funções gerenciadas orientadas a eventos.
- [API Gateway](https://docs.oracle.com/iaas/Content/APIGateway/home.htm) - Publique e controle endpoints de APIs.
- [Events](https://docs.oracle.com/iaas/Content/Events/home.htm) - Reaja a alterações de recursos OCI.
- [Queue](https://docs.oracle.com/iaas/Content/queue/home.htm) - Desacople aplicações com mensagens assíncronas.
- [Streaming](https://docs.oracle.com/iaas/Content/Streaming/home.htm) - Pipelines de dados em streaming.
- [GoldenGate](https://docs.oracle.com/en/cloud/paas/goldengate-service/index.html) - Integração e replicação de dados em tempo real.
- [Oracle APEX](https://docs.oracle.com/en/database/oracle/apex/index.html) - Desenvolvimento de aplicações low-code.

<a name="devops-automation"></a>

## 🔄 DevOps e Automação

- [OCI DevOps](https://docs.oracle.com/iaas/Content/devops/using/home.htm) - Pipelines de build e deploy gerenciados.
- [OCI Ansible Collection](https://github.com/oracle/oci-ansible-collection) - Módulos Ansible para provisionamento e operação.
- [Oracle Developer DevOps](https://www.oracle.com/developer/devops/) - Integrações com ferramentas de automação e entrega.
- [Pulumi OCI](https://www.pulumi.com/registry/packages/oci/) - Provisionamento de infraestrutura por linguagens de programação (comunidade).

<a name="monitoring-observability"></a>

## 📊 Monitoramento e Observabilidade

- [Monitoring](https://docs.oracle.com/iaas/Content/Monitoring/home.htm) - Métricas, consultas e alarmes.
- [Logging](https://docs.oracle.com/iaas/Content/Logging/home.htm) - Centralize logs de serviços e aplicações.
- [Log Analytics](https://docs.oracle.com/iaas/log-analytics/home.htm) - Explore e correlacione dados de logs.
- [Application Performance Monitoring](https://docs.oracle.com/iaas/application-performance-monitoring/home.htm) - Rastreie desempenho de aplicações.
- [Notifications](https://docs.oracle.com/iaas/Content/Notification/home.htm) - Entregue notificações de eventos e alarmes.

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

<a name="training-certifications"></a>

## 🎓 Treinamentos e Certificações

- [Oracle University](https://education.oracle.com/) - Catálogo oficial de aprendizado e certificações.
- [Oracle LiveLabs](https://livelabs.oracle.com/) - Workshops e atividades práticas.
- [Oracle Cloud Learning](https://www.oracle.com/education/) - Treinamento e desenvolvimento profissional.

<a name="technical-blogs"></a>

## 📝 Blogs Técnicos

- [Oracle Cloud Infrastructure Blog](https://blogs.oracle.com/cloud-infrastructure/) - Artigos de engenharia e anúncios sobre OCI.
- [Oracle Developers Blog](https://blogs.oracle.com/developers/) - Tutoriais e exemplos para desenvolvedores.

<a name="youtube-channels"></a>

## 🎬 Canais do YouTube

- [Oracle Developers](https://www.youtube.com/@OracleDevelopers) - Sessões, demonstrações e tutoriais técnicos.
- [Oracle Learning](https://www.youtube.com/@OracleLearning) - Vídeos de treinamento e demonstrações.

<a name="community-events"></a>

## 👥 Comunidade e Eventos

- [Oracle Cloud Customer Connect](https://community.oracle.com/customerconnect/) - Discussões e recursos da comunidade.
- [Oracle Developer Community](https://community.oracle.com/) - Discussões técnicas e suporte entre pares.
- [Oracle Events](https://www.oracle.com/events/) - Conferências, webinars e workshops.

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
