<p align="center"><a href="https://www.oracle.com/cloud/"><img src="assets/cloud-header.svg" width="330" alt="Oracle Cloud Infrastructure community project"></a></p>

<h1 align="center">Awesome Oracle Cloud Infrastructure</h1>

<p align="center">
  <a href="https://awesome.re"><img src="https://awesome.re/badge.svg" alt="Awesome"></a>
  <a href="https://www.oracle.com/cloud/"><img src="https://img.shields.io/badge/Oracle%20Cloud-powered-C74634.svg" alt="Oracle Cloud powered"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-CC0%201.0-white.svg" alt="CC0 1.0"></a>
  <a href="https://github.com/luisfalcao/awesome-oci/pulls"><img src="https://img.shields.io/badge/PRs-welcome-brightgreen.svg" alt="PRs welcome"></a>
  <a href="https://github.com/luisfalcao/awesome-oci/actions/workflows/links.yml"><img src="https://github.com/luisfalcao/awesome-oci/actions/workflows/links.yml/badge.svg" alt="Build status"></a>
</p>

<p align="center">A curated collection of tools, SDKs, open-source projects, architecture patterns and learning resources for Oracle Cloud Infrastructure (OCI).</p>

<p align="center">English | <a href="README.pt-BR.md">Português (Brasil)</a></p>

> Independent community project maintained in a personal capacity. This is not an official Oracle publication.

## 📑 Contents

- [🚀 Getting Started](#getting-started)
- [🏛️ Architecture & Landing Zones](#architecture-landing-zones)
- [💻 Command Line Tools](#command-line-tools)
- [🧩 SDKs & APIs](#sdks-apis)
- [⚙️ Infrastructure as Code](#infrastructure-as-code)
- [🖥️ Compute & ARM64](#compute-arm64)
- [🌐 Networking](#networking)
- [🔐 Identity & Access Management](#identity-access-management)
- [🛡️ Security & Compliance](#security-compliance)
- [📜 Certificates & PKI](#certificates-pki)
- [💾 Storage & Backup](#storage-backup)
- [🗄️ Databases](#databases)
- [🐳 Containers & Kubernetes](#containers-kubernetes)
- [⚡ Serverless & Integration](#serverless-integration)
- [🔄 DevOps & Automation](#devops-automation)
- [📊 Monitoring & Observability](#monitoring-observability)
- [🧠 Data & Machine Learning](#data-machine-learning)
- [💰 FinOps & Cost Management](#finops-cost-management)
- [☁️ Free Tier & Always Free](#free-tier-always-free)
- [🔗 Multicloud & Hybrid Cloud](#multicloud-hybrid-cloud)
- [♻️ Migration & Disaster Recovery](#migration-disaster-recovery)
- [🐧 Oracle Linux](#oracle-linux)
- [📚 Documentation & Resources](#documentation-resources)
- [🎓 Training & Certifications](#training-certifications)
- [📝 Technical Blogs](#technical-blogs)
- [🎬 YouTube Channels](#youtube-channels)
- [👥 Community & Events](#community-events)
- [🛠️ Practical Examples](#practical-examples)
- [🤝 Contributing](#contributing)
- [👤 Maintainer](#maintainer)
- [📄 License](#license)

<a name="getting-started"></a>

## 🚀 Getting Started

- [OCI Documentation](https://docs.oracle.com/en-us/iaas/Content/) - Service catalog and technical guides.
- [OCI Console](https://cloud.oracle.com/) - Manage cloud resources from the browser.
- [OCI Concepts](https://docs.oracle.com/iaas/Content/GSG/Concepts/baremetalintro.htm) - Learn tenancies, compartments, regions and availability domains.

<a name="architecture-landing-zones"></a>

## 🏛️ Architecture & Landing Zones

- [Oracle Architecture Center](https://docs.oracle.com/en/solutions/) - Reference architectures and implementation playbooks.
- [OCI Baseline Landing Zone](https://github.com/oracle-quickstart/oci-enterprise-scale-baseline-landing-zone) - Enterprise foundation for OCI governance, networking and security.
- [Oracle Quickstarts](https://github.com/oracle-quickstart) - Reusable deployment patterns and sample stacks.

<a name="command-line-tools"></a>

## 💻 Command Line Tools

- [OCI CLI](https://github.com/oracle/oci-cli) - Official command-line client.
- [CLI Guide](https://docs.oracle.com/en-us/iaas/Content/API/SDKDocs/cliusing.htm) - Command syntax, examples and configuration.
- [Developer Resources](https://docs.oracle.com/iaas/Content/devtoolshome.htm) - Cloud Shell and developer tooling.
- [OCI Modules for PowerShell](https://github.com/oracle/oci-powershell-modules) - PowerShell cmdlets for cloud operations.

<a name="sdks-apis"></a>

## 🧩 SDKs & APIs

- [OCI SDKs](https://docs.oracle.com/en-us/iaas/Content/API/Concepts/sdks.htm) - Supported software development kits.
- [REST API Reference](https://docs.oracle.com/en-us/iaas/api/) - Service API operations and request parameters.
- [Python SDK](https://github.com/oracle/oci-python-sdk) - SDK for python applications.
- [Java SDK](https://github.com/oracle/oci-java-sdk) - SDK for java applications.
- [Go SDK](https://github.com/oracle/oci-go-sdk) - SDK for go applications.
- [Typescript SDK](https://github.com/oracle/oci-typescript-sdk) - SDK for typescript applications.
- [.NET SDK](https://github.com/oracle/oci-dotnet-sdk) - SDK for .NET applications.
- [Ruby SDK](https://github.com/oracle/oci-ruby-sdk) - SDK for ruby applications.

<a name="infrastructure-as-code"></a>

## ⚙️ Infrastructure as Code

- [OCI Terraform Provider](https://github.com/oracle/terraform-provider-oci) - Manage OCI resources declaratively.
- [Terraform Provider Reference](https://docs.oracle.com/en-us/iaas/tools/terraform-provider-oci/latest/) - Resource and data source documentation.
- [Resource Manager](https://docs.oracle.com/iaas/Content/ResourceManager/home.htm) - Managed Terraform stacks and jobs.
- [Oracle Terraform Modules](https://github.com/oracle-terraform-modules) - Reusable OCI infrastructure modules.
- [OpenTofu](https://opentofu.org/) - Open-source infrastructure as code engine; check provider compatibility.

<a name="compute-arm64"></a>

## 🖥️ Compute & ARM64

- [Compute](https://docs.oracle.com/iaas/Content/Compute/home.htm) - VMs, bare metal, images and instance lifecycle.
- [OCI Compute](https://www.oracle.com/cloud/compute/) - Compute offerings, flexible shapes and architectures.

<a name="networking"></a>

## 🌐 Networking

- [Virtual Cloud Networks](https://docs.oracle.com/iaas/Content/Network/Concepts/landing.htm) - VCNs, routing, gateways and connectivity.
- [DNS](https://docs.oracle.com/iaas/Content/DNS/home.htm) - DNS zones and traffic management.
- [FastConnect](https://docs.oracle.com/iaas/Content/Network/Concepts/fastconnect.htm) - Private connectivity to OCI.
- [Load Balancer](https://docs.oracle.com/iaas/Content/Balance/home.htm) - Application load balancing.
- [Network Load Balancer](https://docs.oracle.com/iaas/Content/NetworkLoadBalancer/home.htm) - Network-layer load balancing.

<a name="identity-access-management"></a>

## 🔐 Identity & Access Management

- [IAM with Identity Domains](https://docs.oracle.com/iaas/Content/Identity/home.htm) - Users, groups, federation and access policies.
- [IAM without Identity Domains](https://docs.oracle.com/iaas/Content/Identity/home1.htm) - Reference for tenancies without identity domains.
- [Audit](https://docs.oracle.com/iaas/Content/Audit/home.htm) - Review cloud API activity.

<a name="security-compliance"></a>

## 🛡️ Security & Compliance

- [OCI Security Guide](https://docs.oracle.com/iaas/Content/Security/Concepts/security.htm) - Security guidance for OCI workloads.
- [Cloud Guard](https://docs.oracle.com/iaas/Content/cloud-guard/home.htm) - Detect security configuration and activity risks.
- [Bastion](https://docs.oracle.com/iaas/Content/Bastion/home.htm) - Time-limited access to private resources.
- [Vault](https://docs.oracle.com/iaas/Content/KeyManagement/home.htm) - Cryptographic key management.
- [Secret Management](https://docs.oracle.com/iaas/Content/secret-management/home.htm) - Store and manage secrets.
- [Vulnerability Scanning](https://docs.oracle.com/iaas/Content/scanning/home.htm) - Discover supported workload vulnerabilities.
- [Web Application Firewall](https://docs.oracle.com/iaas/Content/WAF/home.htm) - Protect web application endpoints.
- [Network Firewall](https://docs.oracle.com/iaas/Content/network-firewall/home.htm) - Inspect and control network traffic.
- [Data Safe](https://docs.oracle.com/iaas/data-safe/index.html) - Database security and risk assessment.

<a name="certificates-pki"></a>

## 📜 Certificates & PKI

- [OCI Certificates](https://docs.oracle.com/iaas/Content/certificates/home.htm) - Certificate authorities, certificates and lifecycle.

<a name="storage-backup"></a>

## 💾 Storage & Backup

- [Object Storage](https://docs.oracle.com/iaas/Content/Object/home.htm) - Durable object storage and lifecycle policies.
- [Block Volume](https://docs.oracle.com/iaas/Content/Block/home.htm) - Persistent volumes, snapshots and backups.
- [File Storage](https://docs.oracle.com/iaas/Content/File/home.htm) - Managed shared file systems.
- [Archive Storage](https://docs.oracle.com/iaas/Content/Archive/home.htm) - Long-term storage for infrequently accessed data.

<a name="databases"></a>

## 🗄️ Databases

- [Autonomous AI Database](https://docs.oracle.com/en/cloud/paas/autonomous-database/serverless/index.html) - Managed autonomous database workloads.
- [Base Database Service](https://docs.oracle.com/en/cloud/paas/base-database/index.html) - Oracle Database on OCI.
- [MySQL HeatWave](https://docs.oracle.com/iaas/mysql-database/home.htm) - Managed MySQL and HeatWave analytics.
- [OCI Database with PostgreSQL](https://docs.oracle.com/iaas/Content/postgresql/home.htm) - Managed PostgreSQL service.
- [NoSQL Database](https://docs.oracle.com/en/cloud/paas/nosql-cloud/index.html) - Managed NoSQL data store.
- [OCI Cache](https://docs.oracle.com/iaas/Content/ocicache/home.htm) - Managed in-memory caching.
- [Search with OpenSearch](https://docs.oracle.com/iaas/Content/search-opensearch/home.htm) - Managed search and analytics.

<a name="containers-kubernetes"></a>

## 🐳 Containers & Kubernetes

- [OCI Kubernetes Engine (OKE)](https://docs.oracle.com/iaas/Content/ContEng/home.htm) - Managed Kubernetes clusters.
- [Terraform OCI OKE](https://github.com/oracle-terraform-modules/terraform-oci-oke) - Terraform module for clusters and supporting infrastructure.
- [Container Registry](https://docs.oracle.com/iaas/Content/Registry/home.htm) - Store and distribute container images.
- [Container Instances](https://docs.oracle.com/iaas/Content/container-instances/home.htm) - Run containers without managing servers.

<a name="serverless-integration"></a>

## ⚡ Serverless & Integration

- [Functions](https://docs.oracle.com/iaas/Content/Functions/home.htm) - Event-driven managed functions.
- [API Gateway](https://docs.oracle.com/iaas/Content/APIGateway/home.htm) - Publish and govern API endpoints.
- [Events](https://docs.oracle.com/iaas/Content/Events/home.htm) - React to changes in OCI resources.
- [Queue](https://docs.oracle.com/iaas/Content/queue/home.htm) - Decouple applications with asynchronous messaging.
- [Streaming](https://docs.oracle.com/iaas/Content/Streaming/home.htm) - Streaming data pipelines.
- [GoldenGate](https://docs.oracle.com/en/cloud/paas/goldengate-service/index.html) - Real-time data integration and replication.
- [Oracle APEX](https://docs.oracle.com/en/database/oracle/apex/index.html) - Low-code application development.

<a name="devops-automation"></a>

## 🔄 DevOps & Automation

- [OCI DevOps](https://docs.oracle.com/iaas/Content/devops/using/home.htm) - Managed build and deployment pipelines.
- [OCI Ansible Collection](https://github.com/oracle/oci-ansible-collection) - Ansible modules for OCI provisioning and operations.
- [Oracle Developer DevOps](https://www.oracle.com/developer/devops/) - Integrations with external automation and delivery tools.
- [Pulumi OCI](https://www.pulumi.com/registry/packages/oci/) - Infrastructure provisioning through programming languages (community tooling).

<a name="monitoring-observability"></a>

## 📊 Monitoring & Observability

- [Monitoring](https://docs.oracle.com/iaas/Content/Monitoring/home.htm) - Metrics, queries and alarms.
- [Logging](https://docs.oracle.com/iaas/Content/Logging/home.htm) - Centralize service and application logs.
- [Log Analytics](https://docs.oracle.com/iaas/log-analytics/home.htm) - Explore and correlate log data.
- [Application Performance Monitoring](https://docs.oracle.com/iaas/application-performance-monitoring/home.htm) - Trace application performance.
- [Notifications](https://docs.oracle.com/iaas/Content/Notification/home.htm) - Deliver event and alarm notifications.

<a name="data-machine-learning"></a>

## 🧠 Data & Machine Learning

- [Data Science](https://docs.oracle.com/iaas/Content/data-science/using/home.htm) - Build and operate machine learning workloads.
- [Generative AI](https://docs.oracle.com/iaas/Content/generative-ai/home.htm) - Managed generative model inference and related capabilities.
- [Analytics Cloud](https://docs.oracle.com/iaas/analytics-cloud/index.html) - Business intelligence and data visualization.

<a name="finops-cost-management"></a>

## 💰 FinOps & Cost Management

- [OCI Pricing](https://www.oracle.com/cloud/pricing/) - Published rates and cost estimation resources.
- [Billing and Cost Management](https://docs.oracle.com/iaas/Content/Billing/home.htm) - Cost analysis, budgets and usage reporting.
- [Cloud Advisor](https://docs.oracle.com/iaas/Content/CloudAdvisor/home.htm) - Resource optimization recommendations.
- [Compartment Quotas](https://docs.oracle.com/iaas/Content/Quotas/home.htm) - Control resource allocation by compartment.
- [Tagging](https://docs.oracle.com/iaas/Content/Tagging/home.htm) - Organize resources and attribute costs.

<a name="free-tier-always-free"></a>

## ☁️ Free Tier & Always Free

- [Oracle Cloud Free Tier](https://www.oracle.com/cloud/free/) - Current introductory offers and eligibility.
- [Always Free Resources](https://docs.oracle.com/en-us/iaas/Content/FreeTier/freetier_topic-Always_Free_Resources.htm) - Authoritative eligibility rules, quotas and regional restrictions.
- [Awesome Oracle Cloud Free Tier](https://github.com/neitsab/awesome-oracle-cloud-free-tier) - Community links for free-tier projects.

> Review current limits, home-region eligibility, capacity and pricing before provisioning. Budget alerts do not prevent charges.

<a name="multicloud-hybrid-cloud"></a>

## 🔗 Multicloud & Hybrid Cloud

- [Interconnect for AWS](https://docs.oracle.com/iaas/Content/multicloud/interconnect-aws.htm) - Cross-cloud network connectivity.
- [Oracle AI Database@AWS](https://docs.oracle.com/iaas/Content/database-at-aws/oaaws.htm) - Oracle database services integrated with AWS.
- [Dedicated Region](https://docs.oracle.com/iaas/Content/dedicated/dedicated-region/dedicated-region-overview.htm) - Dedicated OCI regions.
- [Compute Cloud@Customer](https://docs.oracle.com/iaas/compute-cloud-at-customer/ccc/home.htm) - OCI compute capabilities at customer sites.

<a name="migration-disaster-recovery"></a>

## ♻️ Migration & Disaster Recovery

- [Oracle Cloud Migrations](https://docs.oracle.com/iaas/Content/cloud-migration/home.htm) - Plan and execute supported migrations to OCI.
- [Database Migration](https://docs.oracle.com/iaas/database-migration/index.html) - Migrate databases to Oracle Cloud.
- [Full Stack Disaster Recovery](https://docs.oracle.com/iaas/disaster-recovery/index.html) - Orchestrate recovery of application stacks.

<a name="oracle-linux"></a>

## 🐧 Oracle Linux

- [Oracle Linux](https://docs.oracle.com/iaas/oracle-linux/home.htm) - Oracle Linux documentation for OCI.
- [OS Management Hub](https://docs.oracle.com/iaas/osmh/doc/home.htm) - Manage operating system updates and software.
- [Oracle Linux Yum Server](https://yum.oracle.com/) - Packages and repository information.

<a name="documentation-resources"></a>

## 📚 Documentation & Resources

- [OCI Release Notes](https://docs.oracle.com/iaas/releasenotes/index.htm) - Service announcements and recent changes.
- [Oracle Open Source](https://github.com/oracle) - Public Oracle repositories.
- [Oracle Cloud Status](https://ocistatus.oraclecloud.com/) - Public service health and incident information.

<a name="training-certifications"></a>

## 🎓 Training & Certifications

- [Oracle University](https://education.oracle.com/) - Official learning and certification catalog.
- [Oracle LiveLabs](https://livelabs.oracle.com/) - Hands-on workshops and guided exercises.
- [Oracle Cloud Learning](https://www.oracle.com/education/) - Training and professional development resources.

<a name="technical-blogs"></a>

## 📝 Technical Blogs

- [Oracle Cloud Infrastructure Blog](https://blogs.oracle.com/cloud-infrastructure/) - OCI engineering articles and announcements.
- [Oracle Developers Blog](https://blogs.oracle.com/developers/) - Developer tutorials and examples.

<a name="youtube-channels"></a>

## 🎬 YouTube Channels

- [Oracle Developers](https://www.youtube.com/@OracleDevelopers) - Developer sessions, demos and technical tutorials.
- [Oracle Learning](https://www.youtube.com/@OracleLearning) - Training videos and product walkthroughs.

<a name="community-events"></a>

## 👥 Community & Events

- [Oracle Cloud Customer Connect](https://community.oracle.com/customerconnect/) - Community discussions and resources.
- [Oracle Developer Community](https://community.oracle.com/) - Technical discussions and peer support.
- [Oracle Events](https://www.oracle.com/events/) - Conferences, webinars and workshops.

<a name="practical-examples"></a>

## 🛠️ Practical Examples

- [OCI CLI](examples/oci-cli/README.md) - Read-only inventory queries.
- [Terraform](examples/terraform/README.md) - Query OCI regions.
- [Ansible](examples/ansible/README.md) - Query regions with the OCI collection.

<a name="contributing"></a>

## 🤝 Contributing

Contributions are welcome. Read the [contribution guidelines](CONTRIBUTING.md) and the [code of conduct](CODE_OF_CONDUCT.md).

<a name="maintainer"></a>

## 👤 Maintainer

**Luis Falcão** | Cloud Engineer & Developer | [@luisfalcao](https://github.com/luisfalcao)

<a name="license"></a>

## 📄 License

The original curated content and examples are available under [CC0 1.0 Universal](LICENSE). External resources retain their respective licenses and trademarks.

---

<table width="100%">
  <tr>
    <td align="left">© 2026 <a href="mailto:luis.falcao@oracle.com">Luis Falcão</a></td>
    <td align="right">Special thanks to <a href="https://github.com/victorshinya">Victor Shinya</a> for the inspiration.</td>
  </tr>
</table>
