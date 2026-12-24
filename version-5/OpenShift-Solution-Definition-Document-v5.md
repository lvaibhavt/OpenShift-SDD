# Document Control

## Version Control

| Version | Author | Date | Comment |
|:--|:--|:--|:--|
| 0.1 | [Author] | 24 December 2026 | First condensed draft |

## Team

| Name | E-Mail | Role | Company |
|:--|:--|:--|:--|
| [Name] | [E-mail] | OpenShift Black Belt | Oracle |
| [Name] | [E-mail] | Account Cloud Engineer | Oracle |
| [Name] | [E-mail] | [Role] | ABC Company |

## Abbreviations and Acronyms

| Term | Meaning |
|:--|:--|
| AD / FD | Availability Domain / Fault Domain |
| CPE | Customer-Premises Equipment |
| CSI | Container Storage Interface |
| DRG | Dynamic Routing Gateway |
| HA / DR | High Availability / Disaster Recovery |
| IAM | Identity and Access Management |
| MFA | Multi-Factor Authentication |
| MTC | Migration Toolkit for Containers |
| NSG | Network Security Group |
| OCI | Oracle Cloud Infrastructure |
| OCIR | OCI Container Registry |
| ODF | OpenShift Data Foundation |
| PV | Persistent Volume |
| RWO / RWX | ReadWriteOnce / ReadWriteMany (volume access modes) |
| TBC | To Be Confirmed |
| VCN | Virtual Cloud Network |

## Document Purpose

This document defines the solution for migrating ABC Company's Red Hat OpenShift platform from its data center to OCI. It covers the current state, the target architecture, the migration approach and the project scope.

It is a living document. Items marked **TBC** are confirmed with ABC Company during the design phase.

# Business Context

ABC Company runs its containerized applications on Red Hat OpenShift in its own data center. It plans to move this platform to OCI and already has a FastConnect link between the two.

| Topic | Detail |
|:--|:--|
| Business driver | TBC (for example data center exit, hardware refresh, cost or scale) |
| Target date | TBC |
| Applications in scope | TBC |

## Executive Summary

ABC Company will move its on-premises OpenShift workloads to a new, customer-managed OpenShift cluster on OCI. The application platform stays the same, so teams keep their existing OpenShift skills and tools.

- **Target:** a highly available OpenShift cluster in one OCI region, running in private subnets.
- **Migration:** the new cluster is built alongside the existing one. Applications move in waves over the existing FastConnect link, and the source cluster stays available as a fallback until cutover is accepted.
- **Next step:** confirm the current inventory, target region and cutover window, so that sizing and timeline can be finalized.

## Workload Business Value

- **Lower migration risk:** applications stay on OpenShift, which limits the changes needed.
- **Less infrastructure to run:** OCI provides the compute, storage and network, so ABC Company no longer maintains hardware for this platform.
- **Capacity on demand:** worker nodes can be added or resized as demand changes.
- **Room to grow:** other OCI services and regions are available for later needs, such as disaster recovery.

# Workload Requirements and Architecture

## Overview

The project has three objectives:

1. Build an OpenShift cluster on OCI that meets ABC Company's availability and security needs.
2. Migrate the agreed applications, their images and their persistent data.
3. Hand over a working platform to ABC Company's operations team.

## Non-Functional Requirements

### Regulations and Compliance

No regulatory or compliance requirements have been specified yet. Data residency needs, if any, will guide the choice of OCI region.

### Environments

| Environment | Target Size of the OCP Cluster | Location | Scope |
|:--|:--|:--|:--|
| Production | TBC | OCI region TBC | Migrate |
| Non-production | TBC | OCI region TBC | TBC |

### High Availability and Disaster Recovery Requirements

| Area | Requirement |
|:--|:--|
| Control plane | Three nodes, no single point of failure |
| Workers | At least three nodes |
| Backup | Cluster state (etcd), application configuration and persistent data |
| Disaster recovery | Second region: TBC. Recovery point and recovery time objectives: TBC |

### Cluster Monitoring and Scaling Requirements

- Monitoring and alerting for nodes, cluster services and applications.
- Automatic scaling of pods, and of worker nodes where needed.

### Security Requirements

No specific requirements have been specified yet. The [mandatory best practices](#mandatory-security-best-practices) below apply as the baseline.

## Current State Architecture

### Current State Red Hat OpenShift Architecture

![Current state architecture](diagrams/current_state.png)

| Item | Current state |
|:--|:--|
| Data center location | TBC |
| OpenShift version and subscription | TBC |
| Node platform | TBC (virtual machines or bare metal) |
| Connectivity to OCI | FastConnect in place, bandwidth TBC |
| Persistent storage | TBC |
| Image registry | TBC |
| Monitoring and backup | TBC |
| Databases used by the applications | TBC |

| Environment | # Master Nodes | # Worker Nodes | vCPUs Per Node | Memory GB Per Node | Storage GB Per Node | Shared Storage in GB | Scope |
|:--|:--|:--|:--|:--|:--|:--|:--|
| Production | TBC | TBC | TBC | TBC | TBC | TBC | Migrate |
| Non-production | TBC | TBC | TBC | TBC | TBC | TBC | TBC |

## Future State Architecture

### Mandatory Security Best Practices

ABC Company implements these controls before the workload is deployed, and approves any deviation.

| Category | Topic | Details |
|:--|:--|:--|
| User management | IAM Default Domain | [MFA](https://docs.oracle.com/en-us/iaas/Content/Identity/mfa/understand-multi-factor-authentication.htm) enforced for all non-federated users, with [Adaptive Security](https://docs.oracle.com/en-us/iaas/Content/Identity/adaptivesecurity/overview.htm) enabled |
| User management | OCI emergency users | No more than three non-federated accounts, each assigned to an individual and protected by MFA |
| User management | OCI administrators | Federated with ABC Company's identity provider |
| User management | Application users | Kept outside the Default Domain |
| Cloud posture | [Cloud Guard](https://docs.oracle.com/en-us/iaas/cloud-guard/using/part-start.htm) | Enabled at the root compartment |
| Cloud posture | [Vulnerability Scanning](https://docs.oracle.com/en-us/iaas/scanning/home.htm) | Enabled at the root compartment |
| Monitoring | [SIEM integration](https://docs.oracle.com/en-us/iaas/Content/cloud-adoption-framework/siem-integration.htm) | OCI logs sent to the existing SIEM system |
| Additional services | [Budgets](https://docs.oracle.com/en-us/iaas/Content/Billing/Tasks/managingbudgets.htm) | Budget alerts for unexpected spending |

### OCI Secure Landing Zone Architecture for OpenShift

The design follows the [Oracle Enterprise Landing Zone v2](https://docs.oracle.com/en-us/iaas/Content/cloud-adoption-framework/landing-zone-v2.htm) guidelines:

- A dedicated compartment and VCN for OpenShift.
- Groups and IAM policies that separate OpenShift, network and security administration.
- Separate compartments for each cluster, if there is more than one.

### OpenShift Architecture in OCI

![Target architecture](diagrams/target.png)

| Component | Design |
|:--|:--|
| Control plane | Three nodes in a private subnet |
| Workers | Three or more nodes in a private subnet |
| Load balancers | OCI Load Balancers for the OpenShift API and for applications, shown as private. Internet access to applications: TBC |
| DNS | OCI DNS for cluster and application names |
| OCI integration | Cloud Controller Manager for load balancers, CSI driver for Block Volumes |
| OpenShift version | TBC, aligned with the source cluster and the migration tool |

### OpenShift Installation Options

<details>
<summary><b>Assisted Installer (proposed)</b> – Oracle's recommendation for most customers. Needs internet access to the Red Hat console. <i>Click to show or hide the workflow.</i></summary>

<br>

![Assisted Installer workflow: define the cluster and generate the ISO in the Red Hat console, upload it and run the stack in OCI, copy the manifest back, then install](animations/assisted-installer.gif)

</details>

<details>
<summary><b>Agent-based Installer, connected</b> – For more control or custom automation. Needs internet access. <i>Click to show or hide the workflow.</i></summary>

<br>

![Connected Agent-based Installer workflow: first stack run, copy the outputs, create the ISO on a workstation, upload it, second stack run, automatic installation](animations/agent-connected.gif)

</details>

<details>
<summary><b>Agent-based Installer, disconnected</b> – For clusters without internet access. Needs a mirror registry and a web server. <i>Click to show or hide the workflow.</i></summary>

<br>

![Disconnected Agent-based Installer workflow: mirror the images, first stack run, create the ISO and rootfs on a workstation, upload them, second stack run, automatic installation](animations/agent-disconnected.gif)

</details>

<details>
<summary><b>Manual installation</b> – For customers who must use their own DNS and load balancer. No OCI stack, OCI Load Balancer or OCI DNS. Works with or without internet access. <i>Click to show or hide the workflow.</i></summary>

<br>

![Manual installation workflow: create the network by hand, set up your own DNS and load balancer, create the ISO on a workstation, import it as a custom image, launch the nodes, automatic installation](animations/manual-install.gif)

</details>

With the first three options, the OCI resources can be created with the [Terraform stack from Oracle](https://github.com/oracle-quickstart/oci-openshift). With the manual installation, every resource is created by hand.

### OpenShift Storage Options

| Option | Use |
|:--|:--|
| **OCI Block Volumes with CSI (proposed default)** | Persistent volumes used by one node at a time (RWO) |
| OCI File Storage | Shared file volumes (RWX) |
| OpenShift Data Foundation | Block, file and object storage inside the cluster, if the current applications depend on it |

The final choice depends on the storage the applications use today.

## Solution Considerations

### High Availability and Disaster Recovery

#### OCI Resilience and Recovery

Nodes are spread across Availability Domains in a multi-AD region, or across Fault Domains in a single-AD region. See [OCI regions and availability domains](https://docs.oracle.com/en-us/iaas/Content/General/Concepts/regions.htm).

#### OpenShift High Availability

- OCI Load Balancers send API and application traffic only to healthy nodes.
- OpenShift restarts failed pods and reschedules them on healthy nodes.
- Backups are stored in OCI Object Storage. A disaster recovery cluster in a second region can be added if required.

#### OpenShift Monitoring Requirements

The built-in OpenShift monitoring stack (Prometheus and Alertmanager) is the baseline. ABC Company's existing monitoring tool can be integrated if required.

### Security

#### OCI Shared Security Responsibility Model

| Oracle | ABC Company |
|:--|:--|
| Data centers, hardware and the OCI services | OCI configuration, OpenShift platform, applications, data and user access |

#### Security Posture of Running OpenShift in OCI

- **Network:** nodes in private subnets, with traffic limited by NSGs and security lists.
- **Data:** encrypted at rest by OCI storage and in transit with TLS.
- **Access:** OCI IAM for cloud resources, OpenShift role-based access control for the cluster.
- **Workloads:** network policies, pod security controls and image scanning.
- **Audit:** OCI and OpenShift audit logs are kept for traceability.

### Networking

| Component | Role in this solution |
|:--|:--|
| VCN | Dedicated to OpenShift. Address range TBC, with no overlap with on-premises networks |
| Private subnets | Separate subnets for load balancers and cluster nodes |
| DRG | Connects the VCN to FastConnect |
| NAT Gateway | Outbound internet access for installation and updates |
| Service Gateway | Private access to Object Storage and OCIR |

#### Optional Network Connectivity Between On-Premises and OCI

##### IPsec VPN

Not required, because FastConnect is in place. It can be added as an encrypted backup path.

##### Fast Connect

The existing FastConnect link carries both migration traffic and day-to-day access. Before migration, the team confirms:

- Bandwidth. The project assumes at least 1 Gbps.
- Private peering to the DRG, and routes to the new VCN.
- Redundancy of the link.

### Storage Architecture

| Data | Storage |
|:--|:--|
| Boot volumes and etcd | OCI Block Volumes |
| Application volumes (RWO) | OCI Block Volumes through CSI |
| Shared application files (RWX) | OCI File Storage, if needed |
| Container images | OCI Container Registry |
| Backups | OCI Object Storage |

### Operating Model, Monitoring, and Management

ABC Company operates OpenShift on OCI, as it does on-premises today. It can use its existing Red Hat subscription, or buy OpenShift through a private offer in Oracle Marketplace.

#### OpenShift Support

| Topic | Contact |
|:--|:--|
| OpenShift platform | Red Hat Support |
| OCI compute, storage and network | Oracle Support |
| Daily operations | ABC Company or its chosen partner |

### Migrating Workloads between OpenShift Clusters

![Migration approach](diagrams/migration.png)

| Step | Activity |
|:--|:--|
| 1. Assess | List applications, images, volumes and dependencies, then group them into waves |
| 2. Prepare | Build the target cluster, test FastConnect and copy images to OCIR |
| 3. Pilot | Migrate one low-risk application and measure the duration |
| 4. Migrate | Move application definitions and persistent data wave by wave |
| 5. Cut over | Run a final data sync, test, then switch DNS to OCI |
| 6. Close | Retire the source cluster after acceptance |

**Fallback:** until cutover is accepted, traffic can be switched back to the source cluster. Any data written on OCI after cutover needs its own fallback plan.

#### OpenShift Native Migration Tools

| Tool | Use for ABC Company |
|:--|:--|
| **Migration Toolkit for Containers (proposed)** | Moves namespaces, application resources and persistent data between clusters. Support for the source and target versions must be confirmed |
| Migration Toolkit for Virtualization | Only if virtual machines are also moved to OpenShift Virtualization |
| Redeploy from Git or pipelines | Applications without persistent data that already have automated deployment |

### Target OpenShift on OCI Architecture sizing

Sizing is finalized from the current inventory. On x86 shapes, one OCPU equals two vCPUs.

| Environment | # Master Nodes | # Worker Nodes | OCPU Per Node | Memory GB Per Node | Storage GB Per Node | Shared Storage in GB | Scope |
|:--|:--|:--|:--|:--|:--|:--|:--|
| Production | 3 | TBC (minimum 3) | TBC | TBC | TBC | TBC | Migrate |
| Non-production | TBC | TBC | TBC | TBC | TBC | TBC | TBC |

# Project Implementation (Oracle Implementations Only)

This chapter applies only if Oracle delivers the project.

## Solution Scope

### Disclaimer

Scope and any changes to it must be agreed by both ABC Company and Oracle. Changes may affect milestones. Anything not stated as in scope is out of scope.

### Overview

Oracle designs the target architecture, builds the OpenShift environment on OCI and supports ABC Company in migrating its applications.

### Business Value

Oracle engineers apply proven OCI practices to the design and build, and transfer their knowledge to ABC Company's team.

### Success Criteria

- The OpenShift cluster on OCI runs as designed in this document.
- The agreed applications run on OCI and pass ABC Company's tests.
- ABC Company's team can operate the platform independently.

## Workplan

### Deliverables

- Solution Definition Document (this document).
- Knowledge sharing session.

### Included Activities

- Set up the OCI foundation and landing zone for OpenShift.
- Configure routing between FastConnect and the new VCN.
- Deploy OpenShift and the agreed storage.
- Set up monitoring and backups.
- Support the migration of the agreed applications.

### Timeline

| Phase | Duration |
|:--|:--|
| Assess and design | TBC |
| Build and pilot | TBC |
| Migration waves | TBC |
| Cutover and handover | TBC |

### Implementation RACI

| SN | Activity Details | ORACLE | Customer |
|:--|:--|:--|:--|
| 1 | Kick off the project | R, A | C |
| 2 | Manage the project | R | A |
| 3 | Provide access to the OCI tenancy | I | R, A |
| 4 | Set up the OCI foundation | R, A | A, C |
| 5 | Configure on-premises to OCI connectivity | R, A | A, C |
| 6 | Deploy OpenShift on OCI | R, C | R, A |
| 7 | Migrate containerized applications | C | R, A |
| 8 | Configure disaster recovery | C | R, A |
| 9 | Implement the storage architecture | R, A, C | R, A, C |
| 10 | Set up backups and monitoring | A, C | R, A |

**R** = Responsible, **A** = Accountable, **C** = Consulted, **I** = Informed

### Assumptions

- FastConnect provides at least 1 Gbps and is available for the whole migration.
- The new VCN address range does not overlap with on-premises networks.
- The tenancy has enough service limits for the target sizing.
- ABC Company arranges the downtime needed for cutover.
- Work is done remotely during standard office hours.
- The project does not depend on the timing of other projects.
- Extra effort beyond this scope goes through change control.

### Obligations

ABC Company will:

- Provide access to the OCI tenancy and the on-premises environment.
- Hold valid Oracle Cloud, Red Hat and third-party subscriptions and support contracts.
- Confirm application compatibility, test the applications and fix application issues.
- Manage its third-party vendors.
- Make sure its team has basic OCI and OpenShift training.

### Risks

| Risk ID | Risk | Mitigation |
|:--|:--|:--|
| RI01 | Subscriptions or service limits are not ready | Check both before the build starts |
| RI02 | FastConnect bandwidth is too low for the data volume | Test throughput and size the migration waves accordingly |
| RI03 | Applications are not compatible with the target version | Assess early and run a pilot |
| RI04 | Data loss or longer downtime during cutover | Take backups, rehearse the cutover and agree a fallback plan |
| RI05 | Poor performance after migration | Test under load, monitor and adjust sizing |
| RI06 | Integrations such as monitoring or backup fail | Test integrations before go-live |
| RI07 | Prerequisites are delayed | Assign an owner and a date to each one |
| RI08 | The operations team lacks the required skills | Complete training before handover |

### Transition Plan

#### Introduction

After the project, ABC Company or its chosen partner takes ownership of the environment. Ongoing contacts are the Oracle Account Cloud Engineer, the Cloud Adoption Manager and [My Oracle Support](https://support.oracle.com/portal/).

#### Transition Acceptance

A closure session takes place within one to two weeks after the deliverables are complete. ABC Company then takes over operations, and Oracle's project access to the tenancy is removed. No formal sign-off is required.

# Annex

## Oracle Security, Identity, and Compliance

- [OCI security strategy](https://docs.oracle.com/en-us/iaas/Content/cloud-adoption-framework/security-strategy.htm)
- [OCI security pillar and shared security model](https://docs.oracle.com/en-us/iaas/Content/cloud-adoption-framework/security.htm)

## References

- [Best practices framework for OCI](https://docs.oracle.com/en/solutions/oci-best-practices)
- [OCI Security Guide](https://docs.oracle.com/en-us/iaas/Content/Security/Concepts/security_guide.htm)
- [OpenShift on OCI Terraform stack](https://github.com/oracle-quickstart/oci-openshift)

## Compliance and Regulations

Security and compliance in the cloud are shared between Oracle and ABC Company, as described in the [shared responsibility model](#oci-shared-security-responsibility-model).

## Additional Resources

- [Oracle Cloud Compliance](https://www.oracle.com/corporate/cloud-compliance/)
- [Oracle Cloud Security Practices](https://www.oracle.com/corporate/security-practices/cloud/)
- [Oracle Cloud Services contracts](https://www.oracle.com/contracts/cloud-services/#online)
