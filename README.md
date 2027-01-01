# Enterprise Blueprints: Apps for Dataverse

> **About this project:** Enterprise Blueprints: Apps for Dataverse is a personal open source project maintained by Jeremy Hofmann and sponsored by Civgentic LLC. It continues the work of [microsoft/industry-apps](https://github.com/microsoft/industry-apps), which Microsoft has archived, and is released under the same [MIT license](LICENSE). This project is not affiliated with, endorsed by, or supported by Microsoft.

Welcome to Enterprise Blueprints: Apps for Dataverse, a collection of standardized, reusable starter app templates for Microsoft Dataverse, purpose-built for common business processes across industries. Each module defines entities, relationships, and field specifications that align with real-world operational needs. By adopting these apps, organizations and solution builders can accelerate Power Platform and Dynamics 365 deployments, ensure data consistency across programs, and reduce the cost of custom development. Whether you are building case management, process tracking, asset management, or other business solutions, these modules provide a ready-to-use foundation that is extensible, interoperable, and maintained under an open MIT license.

The [docs site](https://enterprise-blueprints.github.io/apps-for-dataverse/) lets you explore each module's tables, columns, choices, relationships, forms, views and app, with its design notes, changelog and downloads. [Goal, approach and progress](docs/overview.md) says how far the work has got.

## 📁 Repository Structure

Solutions are organized into domain-based categories:

### Solution Categories

- **core/** - Core: people, organization units, locations and the reference data every module uses
- **features/** - Shared features: process automation, knowledge management, shift scheduling, records management
- **foundation/** - Foundation solutions: records several domain modules in one business area share, such as the Adjudication and Workforce foundations
- **adjudication/** - Appeals and Court Case Management, on the Adjudication foundation
- **oversight/** - Investigations and personnel security
- **public-services/** - Contact Center, and Programs and Services until Public Benefits replaces it
- **workforce/** - Hiring, Positions, Personnel, Misconduct and EEO, on the Workforce foundation; Learning, benefits, time and expenses, gamification
- **financial/** - Financial management
- **administrative/** - Executive coordination, event management, member organizations
- **operations/** - Asset management, IT service management, operational excellence, project tracking, request tracker

The business areas follow the topics of the [Enterprise Blueprints library](https://enterprise-blueprints.github.io/). Modules in `administrative/` and `operations/` don't match a library domain yet.

### Supporting Tools

- **ui-tools/** - Web-based management interface for Dataverse operations (FastAPI backend, Vite frontend, Dataverse client library)

Each solution module typically contains:

- Dataverse solution files (.cdsproj)
- Entity definitions and relationships
- BUILD.md documentation
- PowerShell deployment scripts

## 🛠️ Contributing

Contributions and suggestions are welcome. To get started:

1. Check the [open issues](https://github.com/enterprise-blueprints/apps-for-dataverse/issues), or open a new one to describe the change you'd like to make.
2. Fork the repository, make your changes on a branch, and open a pull request.
3. Keep each pull request focused on one module or one change, and update the module's BUILD.md when it's affected.

No contributor license agreement is required. By submitting a pull request, you agree that your contribution is licensed under this project's [MIT license](LICENSE).

This project follows the [Contributor Covenant](CODE_OF_CONDUCT.md). Please report security issues privately as described in [SECURITY.md](SECURITY.md), not in public issues.

## ™️ Trademarks

This project builds on Microsoft Dataverse, Power Platform, and Dynamics 365. Those names are trademarks of Microsoft Corporation and are used here only to describe compatibility. Their use does not imply any affiliation with or endorsement by Microsoft. Any use of third-party trademarks or logos is subject to those third parties' policies.

## 📌 Intended Use

The modules in this repository are provided as **reference implementations** for learning, experimentation, and as a starting point for building production-ready applications.

They are **not** designed to be deployed directly to a production environment without additional development, testing, and validation. Any organization planning to use these modules in production should:

* Adapt and extend the solutions to meet specific business and technical requirements
* Integrate them into the organization’s **Application Lifecycle Management (ALM)** processes
* Perform full **security, compliance, and performance reviews**
* Apply updates, fixes, and enhancements as needed

These modules are meant to accelerate solution design and reduce initial build time, but the responsibility for ensuring readiness, compliance, and ongoing maintenance lies with the implementing organization.

## ⚖️ Support 

The modules in this repository are provided **“as is”** without warranty of any kind, express or implied, including but not limited to the warranties of merchantability, fitness for a particular purpose, and non-infringement.

As open source, these solutions are **not** official Microsoft products and are **not** covered by any Microsoft support agreement. Neither Jeremy Hofmann nor Civgentic LLC provides a service-level commitment for them. See [SUPPORT.md](SUPPORT.md) for how to get help. No guarantee is made regarding the accuracy, completeness, performance, or continued availability of these modules.

Use of these modules is at your own risk. You are responsible for evaluating their suitability for your environment, performing necessary security reviews, and ensuring compliance with applicable laws, regulations, and policies.

By installing or using these modules, you acknowledge that no obligation exists for Microsoft, Civgentic LLC, or the repository maintainers to provide support, updates, or maintenance, and that any assistance provided is voluntary and without guarantee.
