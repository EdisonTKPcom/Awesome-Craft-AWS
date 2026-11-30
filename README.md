<div align="center">

# Awesome Craft AWS [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

> A curated list of open-source tools for Amazon Web Services, including official SDKs and CLIs, infrastructure as code, local emulators, EKS and container tools, serverless frameworks, AI tooling, cost and FinOps utilities, security posture tools and learning material.

<img src="assets/craft-aws.svg" alt="Pixel-art amber rack-room with server stacks, infrastructure blocks and a cost ledger on a workbench, labelled CRAFT AWS" width="100%">

![Tools](https://img.shields.io/badge/tools-59-6366f1?style=for-the-badge)
[![Categories](https://img.shields.io/badge/categories-9-0ea5e9?style=for-the-badge)](#contents)
[![Combined stars](https://img.shields.io/badge/combined_stars-481.1k-f59e0b?style=for-the-badge&logo=github)](#-leaderboard)
[![Stars](https://img.shields.io/github/stars/EdisonTKPcom/Awesome-Craft-AWS?style=for-the-badge&color=22c55e)](https://github.com/EdisonTKPcom/Awesome-Craft-AWS/stargazers)
[![Last commit](https://img.shields.io/github/last-commit/EdisonTKPcom/Awesome-Craft-AWS?style=for-the-badge&color=ec4899)](https://github.com/EdisonTKPcom/Awesome-Craft-AWS/commits/main)

</div>

Amazon Web Services itself is a proprietary cloud platform and is not an entry. This list covers open-source SDKs, CLIs, infrastructure-as-code tools, local emulators, container and Kubernetes tooling, serverless frameworks, AI helpers, FinOps and security tools, and learning material that target AWS. Descriptions come from each project's own README. Offensive security tools are marked for authorized testing only. AWS Copilot CLI reached end-of-support on 12 June 2026 and its repository is archived, so it is not listed. General DevOps platforms such as Terraform itself are listed in Awesome Craft DevOps; this list keeps the AWS provider and modules. Every GitHub entry below was checked on 2026-11-20.

## Contents

- [Dashboard](#dashboard)
- [Official SDKs and CLIs](#official-sdks-and-clis)
- [Infrastructure as code](#infrastructure-as-code)
- [Local emulators](#local-emulators)
- [Containers and Kubernetes](#containers-and-kubernetes)
- [Serverless frameworks](#serverless-frameworks)
- [AI tools](#ai-tools)
- [Cost and FinOps](#cost-and-finops)
- [Security posture](#security-posture)
- [Learning and documentation](#learning-and-documentation)
- [Related lists](#related-lists)
- [Star history](#star-history)

## Dashboard

<style>
.ev-fact{border-bottom:3px solid #0f172a;padding-bottom:1px}
.ev-goal{border-bottom:3px dashed #0f172a;padding-bottom:1px}
.ev-est{border-bottom:3px dotted #0f172a;padding-bottom:1px}
</style>

<table>
<tr>
<td align="center"><h2><span class="ev-fact">59</span></h2>listed projects</td>
<td align="center"><h2><span class="ev-fact">9</span></h2>categories</td>
<td align="center"><h2><span class="ev-est">481.1k</span></h2>combined GitHub stars</td>
<td align="center"><h2><span class="ev-est">98.0k</span></h2>combined forks</td>
<td align="center"><h2><span class="ev-est">51/59</span></h2>pushed in the last 30 days</td>
<td align="center"><h2><span class="ev-fact">11</span></h2>languages</td>
</tr>
</table>

**Evidence tags**

<table>
<tr><th>Tag</th><th>Style</th><th>Meaning</th></tr>
<tr><td><span class="ev-fact">FACT</span></td><td>solid underline</td><td>A measured figure, with the source named.</td></tr>
<tr><td><span class="ev-goal">GOAL</span></td><td>dashed underline</td><td>A stated roadmap, price, ship date or plan, not a result.</td></tr>
<tr><td><span class="ev-est">ESTIMATE</span></td><td>dotted underline</td><td>A sum or count we computed from the facts.</td></tr>
</table>

This snapshot's dashboard has no GOAL figures. None of the dashboard numbers come from project roadmaps.

**Sources and method**

- Star counts, fork counts, licences and archived flags are <span class="ev-fact">FACT</span> values from each project's public GitHub repository page on 2026-11-20. The unauthenticated GitHub REST API was rate-limited on the machine that built this snapshot, so those pages were used instead of `GET /repos`.
- Last-push dates are <span class="ev-fact">FACT</span> values from each repository's commits Atom feed on 2026-11-20. Existence of every GitHub URL was checked with `git ls-remote`.
- Primary languages are <span class="ev-fact">FACT</span> values from the shields.io GitHub linguist language badge on 2026-11-20. Repositories with no detectable language are omitted from the language count.
- Combined stars (<span class="ev-est">481.1k</span>) and combined forks (<span class="ev-est">98.0k</span>) are <span class="ev-est">ESTIMATE</span>s: the arithmetic sum of those per-repository FACT counts, with no weighting and no unique-user deduplication. A person who stars two projects is counted twice. The totals cover only repositories for which that field was counted (59 of 59 entries for stars, 59 of 59 for forks).
- Pushed in the last 30 days (<span class="ev-est">51/59</span>) is an <span class="ev-est">ESTIMATE</span>: the number of listed entries whose FACT last-push date is on or after 2026-10-21. The denominator is the number of entries for which a date was counted.
- Language and category counts, and the licence badges, are <span class="ev-est">ESTIMATE</span>s of FACT fields. Star badges next to each entry update live and may differ from this snapshot.

### 🏆 Leaderboard

Star counts in this table are FACT values from the snapshot. The bars are only a visual scale.

<table>
<tr><th>Rank</th><th>Project</th><th>Kind</th><th align="right">Stars</th><th></th></tr>
<tr><td align="center">🥇</td><td><b>LocalStack</b></td><td>Local emulators</td><td align="right"><span class="ev-fact">65.1k</span></td><td><code>████████████████████</code></td></tr>
<tr><td align="center">🥈</td><td><b>Serverless Framework</b></td><td>Serverless frameworks</td><td align="right"><span class="ev-fact">46.9k</span></td><td><code>██████████████</code></td></tr>
<tr><td align="center">🥉</td><td><b>Firecracker</b></td><td>Containers and Kubernetes</td><td align="right"><span class="ev-fact">38.1k</span></td><td><code>████████████</code></td></tr>
<tr><td align="center">4</td><td><b>SST</b></td><td>Serverless frameworks</td><td align="right"><span class="ev-fact">26.5k</span></td><td><code>████████</code></td></tr>
<tr><td align="center">5</td><td><b>AWS CLI</b></td><td>Official SDKs and CLIs</td><td align="right"><span class="ev-fact">17.4k</span></td><td><code>█████</code></td></tr>
<tr><td align="center">6</td><td><b>Prowler</b></td><td>Security posture</td><td align="right"><span class="ev-fact">15.3k</span></td><td><code>█████</code></td></tr>
<tr><td align="center">7</td><td><b>AWS CDK</b></td><td>Official SDKs and CLIs</td><td align="right"><span class="ev-fact">13.0k</span></td><td><code>████</code></td></tr>
<tr><td align="center">8</td><td><b>Infracost</b></td><td>Cost and FinOps</td><td align="right"><span class="ev-fact">12.6k</span></td><td><code>████</code></td></tr>
<tr><td align="center">9</td><td><b>Terraform AWS provider</b></td><td>Infrastructure as code</td><td align="right"><span class="ev-fact">11.2k</span></td><td><code>███</code></td></tr>
<tr><td align="center">10</td><td><b>Chalice</b></td><td>Official SDKs and CLIs</td><td align="right"><span class="ev-fact">11.1k</span></td><td><code>███</code></td></tr>
</table>


### Stars by category

These category totals are ESTIMATE sums of the per-repository FACT star counts.

```mermaid
pie showData
    title Combined GitHub stars by category
    "Official SDKs and CLIs" : 96396
    "Infrastructure as code" : 38718
    "Local emulators" : 73861
    "Containers and Kubernetes" : 74781
    "Serverless frameworks" : 73387
    "AI tools" : 22718
    "Cost and FinOps" : 26082
    "Security posture" : 56826
    "Learning and documentation" : 18290
```

### Licences

![Apache-2.0](https://img.shields.io/badge/Apache--2.0-38-64748b?style=flat-square) ![Custom](https://img.shields.io/badge/Custom-7-64748b?style=flat-square) ![MIT-0](https://img.shields.io/badge/MIT--0-4-64748b?style=flat-square) ![MIT](https://img.shields.io/badge/MIT-3-64748b?style=flat-square) ![BSD-3-Clause](https://img.shields.io/badge/BSD--3--Clause-3-64748b?style=flat-square) ![MPL-2.0](https://img.shields.io/badge/MPL--2.0-1-64748b?style=flat-square) ![GPL-3.0](https://img.shields.io/badge/GPL--3.0-1-64748b?style=flat-square) ![GPL-2.0](https://img.shields.io/badge/GPL--2.0-1-64748b?style=flat-square) ![AGPL-3.0](https://img.shields.io/badge/AGPL--3.0-1-64748b?style=flat-square)

These badge counts are ESTIMATE tallies of the SPDX identifier recorded for each repository. "Custom" or "None" means GitHub could not match a standard SPDX licence. Where a licence file in the tree could be read, the entry text names it. Read each project licence before you use it. Mixed-licence repositories, non-OSI licences, source-available or open-core projects, and tools that depend on proprietary AWS APIs or accounts are flagged in the entry text.

## Official SDKs and CLIs

Official and community-maintained client libraries, CLIs and developer toolkits for talking to AWS APIs. Amazon Web Services itself is proprietary and is not listed. AWS Copilot CLI reached end-of-support on 12 June 2026 and its repository is archived, so it is not an entry.

- [AWS Amplify Backend](https://github.com/aws-amplify/amplify-backend) - Home of the tools for Amplify's code-first (Gen 2) backend-building experience, which lets you author frontend and backend definitions in TypeScript, with a file convention and Git branch-based environments. ![Stars](https://img.shields.io/github/stars/aws-amplify/amplify-backend?style=flat-square&label=%E2%AD%90)
- [AWS Amplify JavaScript Library](https://github.com/aws-amplify/amplify-js) - A declarative JavaScript library for frontend and mobile developers building cloud-enabled applications. The README states that only v5.x and v6.x are actively supported, and that versions v4 and below are deprecated. ![Stars](https://img.shields.io/github/stars/aws-amplify/amplify-js?style=flat-square&label=%E2%AD%90)
- [AWS CDK](https://github.com/aws/aws-cdk) - The AWS Cloud Development Kit, a framework for defining cloud infrastructure in code. ![Stars](https://img.shields.io/github/stars/aws/aws-cdk?style=flat-square&label=%E2%AD%90)
- [AWS CLI](https://github.com/aws/aws-cli) - The universal command line interface for Amazon Web Services. The licence file is Apache-2.0; GitHub reports no standard SPDX identifier at the repository root. ![Stars](https://img.shields.io/github/stars/aws/aws-cli?style=flat-square&label=%E2%AD%90)
- [AWS SAM CLI](https://github.com/aws/aws-sam-cli) - A CLI for building, testing, debugging and deploying serverless applications that use the AWS Serverless Application Model. ![Stars](https://img.shields.io/github/stars/aws/aws-sam-cli?style=flat-square&label=%E2%AD%90)
- [AWS SDK for .NET](https://github.com/aws/aws-sdk-net) - The official AWS SDK for .NET. ![Stars](https://img.shields.io/github/stars/aws/aws-sdk-net?style=flat-square&label=%E2%AD%90)
- [AWS SDK for Go V2](https://github.com/aws/aws-sdk-go-v2) - The AWS SDK for the Go programming language, version 2. ![Stars](https://img.shields.io/github/stars/aws/aws-sdk-go-v2?style=flat-square&label=%E2%AD%90)
- [AWS SDK for Java V2](https://github.com/aws/aws-sdk-java-v2) - The official AWS SDK for Java, version 2. ![Stars](https://img.shields.io/github/stars/aws/aws-sdk-java-v2?style=flat-square&label=%E2%AD%90)
- [AWS SDK for JavaScript V3](https://github.com/aws/aws-sdk-js-v3) - The modular AWS SDK for JavaScript, version 3. ![Stars](https://img.shields.io/github/stars/aws/aws-sdk-js-v3?style=flat-square&label=%E2%AD%90)
- [AWS SDK for PHP](https://github.com/aws/aws-sdk-php) - The official AWS SDK for PHP. ![Stars](https://img.shields.io/github/stars/aws/aws-sdk-php?style=flat-square&label=%E2%AD%90)
- [AWS SDK for Python (Boto3)](https://github.com/boto/boto3) - The AWS SDK for Python. ![Stars](https://img.shields.io/github/stars/boto/boto3?style=flat-square&label=%E2%AD%90)
- [AWS SDK for Ruby](https://github.com/aws/aws-sdk-ruby) - The official AWS SDK for Ruby. ![Stars](https://img.shields.io/github/stars/aws/aws-sdk-ruby?style=flat-square&label=%E2%AD%90)
- [AWS SDK for Rust](https://github.com/awslabs/aws-sdk-rust) - The AWS SDK for the Rust programming language. ![Stars](https://img.shields.io/github/stars/awslabs/aws-sdk-rust?style=flat-square&label=%E2%AD%90)
- [Chalice](https://github.com/aws/chalice) - A Python serverless microframework for AWS. ![Stars](https://img.shields.io/github/stars/aws/chalice?style=flat-square&label=%E2%AD%90)
- [Powertools for AWS Lambda (Python)](https://github.com/aws-powertools/powertools-lambda-python) - A developer toolkit for implementing serverless best practices in AWS Lambda functions written in Python. The licence file is MIT-0. ![Stars](https://img.shields.io/github/stars/aws-powertools/powertools-lambda-python?style=flat-square&label=%E2%AD%90)
- [Powertools for AWS Lambda (TypeScript)](https://github.com/aws-powertools/powertools-lambda-typescript) - A developer toolkit for implementing serverless best practices in AWS Lambda functions written in TypeScript. The licence file is MIT-0. ![Stars](https://img.shields.io/github/stars/aws-powertools/powertools-lambda-typescript?style=flat-square&label=%E2%AD%90)

## Infrastructure as code

Tools for defining, linting and publishing AWS infrastructure as code. The core Terraform and Pulumi projects are listed in Awesome Craft DevOps; this section keeps the AWS providers, official SAM and CDK-related tools, and widely used AWS modules.

- [CDK Nag](https://github.com/cdklabs/cdk-nag) - Checks CDK applications or CloudFormation templates against best-practice rule packs. ![Stars](https://img.shields.io/github/stars/cdklabs/cdk-nag?style=flat-square&label=%E2%AD%90)
- [CloudFormation Guard](https://github.com/aws-cloudformation/cloudformation-guard) - An open-source policy-as-code evaluation tool, with a domain-specific language for writing rules and validating JSON or YAML such as CloudFormation templates, Kubernetes configurations and Terraform JSON plans. ![Stars](https://img.shields.io/github/stars/aws-cloudformation/cloudformation-guard?style=flat-square&label=%E2%AD%90)
- [CloudFormation Linter](https://github.com/aws-cloudformation/cfn-lint) - A linter that validates AWS CloudFormation YAML and JSON templates, including resource property values and best-practice checks. The licence file is MIT-0. ![Stars](https://img.shields.io/github/stars/aws-cloudformation/cfn-lint?style=flat-square&label=%E2%AD%90)
- [Pulumi AWS](https://github.com/pulumi/pulumi-aws) - A Pulumi resource package that provides multi-language access to Amazon Web Services. ![Stars](https://img.shields.io/github/stars/pulumi/pulumi-aws?style=flat-square&label=%E2%AD%90)
- [Rain](https://github.com/aws-cloudformation/rain) - A development workflow tool for working with AWS CloudFormation. The README states that Rain is deprecated and no longer actively maintained, and recommends the AWS CLI, the AWS CDK, cfn-lint and CloudFormation Guard instead. This repository is archived. This snapshot last saw a push on 2026-07-29. ![Stars](https://img.shields.io/github/stars/aws-cloudformation/rain?style=flat-square&label=%E2%AD%90)
- [Serverless Application Model](https://github.com/aws/serverless-application-model) - The AWS SAM transform, a CloudFormation macro that transforms SAM templates into CloudFormation templates. ![Stars](https://img.shields.io/github/stars/aws/serverless-application-model?style=flat-square&label=%E2%AD%90)
- [Terraform AWS EKS module](https://github.com/terraform-aws-modules/terraform-aws-eks) - A Terraform module to create Amazon EKS resources. ![Stars](https://img.shields.io/github/stars/terraform-aws-modules/terraform-aws-eks?style=flat-square&label=%E2%AD%90)
- [Terraform AWS provider](https://github.com/hashicorp/terraform-provider-aws) - The AWS provider that lets Terraform manage AWS resources. The licence file is MPL-2.0. ![Stars](https://img.shields.io/github/stars/hashicorp/terraform-provider-aws?style=flat-square&label=%E2%AD%90)
- [Terraform AWS VPC module](https://github.com/terraform-aws-modules/terraform-aws-vpc) - A Terraform module to create AWS VPC resources. ![Stars](https://img.shields.io/github/stars/terraform-aws-modules/terraform-aws-vpc?style=flat-square&label=%E2%AD%90)
- [Terraform EKS Blueprints](https://github.com/aws-ia/terraform-aws-eks-blueprints) - Terraform configurations for deploying complete Amazon EKS clusters. This snapshot last saw a push on 2026-09-24. ![Stars](https://img.shields.io/github/stars/aws-ia/terraform-aws-eks-blueprints?style=flat-square&label=%E2%AD%90)

## Local emulators

Tools for developing and testing AWS API behaviour without calling the live service. LocalStack's GitHub repository is the archived Apache-2.0 community tree; the current product image is account-based and is flagged in the entry.

- [LocalStack](https://github.com/localstack/localstack) - A local AWS cloud stack for developing and testing cloud and serverless apps offline. The licence file is Apache-2.0; the README also refers to an End-User License Agreement, and GitHub reports no standard SPDX identifier at the repository root. This repository is archived. The README states that development has moved to a unified LocalStack for AWS image that requires an account, with a free Hobby plan for non-commercial use that the authors describe as offering the same capabilities as this project. This snapshot last saw a push on 2026-03-23. ![Stars](https://img.shields.io/github/stars/localstack/localstack?style=flat-square&label=%E2%AD%90)
- [Moto](https://github.com/getmoto/moto) - A library that lets tests mock out AWS services. ![Stars](https://img.shields.io/github/stars/getmoto/moto?style=flat-square&label=%E2%AD%90)

## Containers and Kubernetes

Open-source tools for running containers and Kubernetes on AWS, including EKS CLIs, the Karpenter autoscaler, Firecracker microVMs and Bottlerocket. Kubernetes itself is not repeated here.

- [Amazon ECR Docker Credential Helper](https://github.com/awslabs/amazon-ecr-credential-helper) - A credential helper for the Docker daemon that makes it easier to use Amazon Elastic Container Registry. ![Stars](https://img.shields.io/github/stars/awslabs/amazon-ecr-credential-helper?style=flat-square&label=%E2%AD%90)
- [Amazon ECS Container Agent](https://github.com/aws/amazon-ecs-agent) - A component of Amazon Elastic Container Service that is responsible for managing containers on behalf of Amazon ECS. ![Stars](https://img.shields.io/github/stars/aws/amazon-ecs-agent?style=flat-square&label=%E2%AD%90)
- [Amazon VPC CNI](https://github.com/aws/amazon-vpc-cni-k8s) - A Kubernetes networking plugin that assigns Elastic Network Interfaces to pods on AWS. ![Stars](https://img.shields.io/github/stars/aws/amazon-vpc-cni-k8s?style=flat-square&label=%E2%AD%90)
- [AWS Load Balancer Controller](https://github.com/kubernetes-sigs/aws-load-balancer-controller) - A Kubernetes controller that provisions Elastic Load Balancers for Kubernetes applications on AWS. ![Stars](https://img.shields.io/github/stars/kubernetes-sigs/aws-load-balancer-controller?style=flat-square&label=%E2%AD%90)
- [Bottlerocket](https://github.com/bottlerocket-os/bottlerocket) - A Linux-based operating system designed for hosting containers. The project is dual-licensed under Apache-2.0 or MIT, at your option; GitHub reports no single SPDX identifier at the repository root. ![Stars](https://img.shields.io/github/stars/bottlerocket-os/bottlerocket?style=flat-square&label=%E2%AD%90)
- [eksctl](https://github.com/eksctl-io/eksctl) - The official CLI for Amazon EKS. The licence file is Apache-2.0; GitHub reports no standard SPDX identifier at the repository root. ![Stars](https://img.shields.io/github/stars/eksctl-io/eksctl?style=flat-square&label=%E2%AD%90)
- [Firecracker](https://github.com/firecracker-microvm/firecracker) - An open-source virtualization technology for creating and managing secure, multi-tenant container and function-based services. Its main component is a virtual machine monitor that uses the Linux Kernel Virtual Machine (KVM) to create and run microVMs. ![Stars](https://img.shields.io/github/stars/firecracker-microvm/firecracker?style=flat-square&label=%E2%AD%90)
- [Karpenter](https://github.com/kubernetes-sigs/karpenter) - A Kubernetes node autoscaler built for flexibility, performance and simplicity. This is the donated Karpenter core; the AWS provider is listed below as Karpenter AWS provider. ![Stars](https://img.shields.io/github/stars/kubernetes-sigs/karpenter?style=flat-square&label=%E2%AD%90)
- [Karpenter AWS provider](https://github.com/aws/karpenter-provider-aws) - The AWS provider for Karpenter, a Kubernetes node autoscaler built for flexibility, performance and simplicity. The earlier GitHub path under the AWS organisation, previously named karpenter, now redirects here. ![Stars](https://img.shields.io/github/stars/aws/karpenter-provider-aws?style=flat-square&label=%E2%AD%90)

## Serverless frameworks

Frameworks for packaging and deploying serverless applications on AWS. AWS SAM CLI and Chalice are listed under Official SDKs and CLIs. Serverless Framework V.4 has a mixed licence, which is flagged in the entry.

- [Serverless Framework](https://github.com/serverless/serverless) - A command-line tool, with YAML configuration, for deploying application code and cloud infrastructure on AWS Lambda and other managed cloud services. The README's V.4 licence section states that the V.4 npm module contains proprietary licensed software, that the original Framework source remains MIT-licensed under packages/serverless, and that the repository root licence covers the proprietary components. The README also states that V.4 requires authentication in the CLI and that non-AWS providers have been deprecated. GitHub reports no standard SPDX identifier at the repository root, where the licence file points to the Serverless customer agreement. ![Stars](https://img.shields.io/github/stars/serverless/serverless?style=flat-square&label=%E2%AD%90)
- [SST](https://github.com/anomalyco/sst) - A tool for building full-stack apps on your own infrastructure. This repository was previously published as sst/sst. ![Stars](https://img.shields.io/github/stars/anomalyco/sst?style=flat-square&label=%E2%AD%90)

## AI tools

Open-source helpers for Amazon Bedrock, MCP servers and agent toolkits that target AWS. The README for the AWS MCP servers repository points to the Agent Toolkit for AWS as its successor. Amazon Q Developer CLI is no longer actively maintained in this tree.

- [Amazon Bedrock samples](https://github.com/aws-samples/amazon-bedrock-samples) - Example code to help customers get started with Amazon Bedrock, covering the available foundation models. The licence file is MIT-0. ![Stars](https://img.shields.io/github/stars/aws-samples/amazon-bedrock-samples?style=flat-square&label=%E2%AD%90)
- [Amazon Q Developer CLI](https://github.com/aws/amazon-q-developer-cli) - An open-source terminal agent formerly shipped as Amazon Q Developer CLI. The README states that this project is no longer being actively maintained and will only receive critical security fixes, and that Amazon Q Developer CLI is now available as Kiro CLI, a closed-source product. This snapshot last saw a push on 2026-04-23. ![Stars](https://img.shields.io/github/stars/aws/amazon-q-developer-cli?style=flat-square&label=%E2%AD%90)
- [AWS MCP servers](https://github.com/awslabs/mcp) - A suite of specialized open-source MCP servers for AWS. The README states that the Agent Toolkit for AWS is the successor to these MCP servers, plugins and skills, while this repository continues to work and accept contributions. ![Stars](https://img.shields.io/github/stars/awslabs/mcp?style=flat-square&label=%E2%AD%90)
- [Strands Agents](https://github.com/strands-agents/harness-sdk) - An open-source, model-driven toolkit for building AI agents in a few lines of code, with a harness and SDKs for Python and TypeScript. This repository was previously published as strands-agents/sdk-python. ![Stars](https://img.shields.io/github/stars/strands-agents/harness-sdk?style=flat-square&label=%E2%AD%90)

## Cost and FinOps

Open-source tools for estimating, inspecting and cleaning up AWS spend and unused resources. Tools that delete account resources are flagged so they are only used on accounts you own or have permission to change.

- [Cloud Custodian](https://github.com/cloud-custodian/cloud-custodian) - A rules engine for cloud security, cost optimisation and governance, with policies written in a YAML DSL that query, filter and take actions on resources. ![Stars](https://img.shields.io/github/stars/cloud-custodian/cloud-custodian?style=flat-square&label=%E2%AD%90)
- [cloud-nuke](https://github.com/gruntwork-io/cloud-nuke) - A tool for cleaning up cloud accounts by deleting (nuking) resources in them. Use only on accounts you own or have permission to change. ![Stars](https://img.shields.io/github/stars/gruntwork-io/cloud-nuke?style=flat-square&label=%E2%AD%90)
- [Infracost](https://github.com/infracost/infracost) - Cloud cost intelligence for engineers, AI coding agents and CI/CD, used to estimate infrastructure costs earlier in the workflow. ![Stars](https://img.shields.io/github/stars/infracost/infracost?style=flat-square&label=%E2%AD%90)
- [Komiser](https://github.com/mlabouardy/komiser) - An open-source, cloud-agnostic resource manager for analysing and managing cloud cost, usage, security and governance, including AWS. The licence file is Elastic License 2.0, which is not OSI-approved. This snapshot last saw a push on 2026-09-10. ![Stars](https://img.shields.io/github/stars/mlabouardy/komiser?style=flat-square&label=%E2%AD%90)

## Security posture

Tools for reviewing AWS security posture, IAM policies and attack paths. Pacu and Prowler are also listed in Awesome Craft Cybersecurity. Offensive or deliberately vulnerable tools are for authorized testing only.

- [Cartography](https://github.com/cartography-cncf/cartography) - A Python tool that pulls infrastructure assets and their relationships into a Neo4j graph database. This repository was previously published as lyft/cartography and now lives under the CNCF organisation. ![Stars](https://img.shields.io/github/stars/cartography-cncf/cartography?style=flat-square&label=%E2%AD%90)
- [CloudGoat](https://github.com/RhinoSecurityLabs/cloudgoat) - A vulnerable-by-design AWS deployment tool for practising cloud security. Use only on accounts you own or have permission to test. ![Stars](https://img.shields.io/github/stars/RhinoSecurityLabs/cloudgoat?style=flat-square&label=%E2%AD%90)
- [CloudMapper](https://github.com/duo-labs/cloudmapper) - A tool for analysing Amazon Web Services environments. This snapshot last saw a push on 2023-11-30. Stale: last push 2024-07-15, more than 12 months before 2026-11-30. ![Stars](https://img.shields.io/github/stars/duo-labs/cloudmapper?style=flat-square&label=%E2%AD%90)
- [CloudSploit](https://github.com/aquasecurity/cloudsploit) - An open-source project for detecting security risks and misconfigurations in cloud accounts, including AWS, Azure, Google Cloud, Oracle Cloud Infrastructure and GitHub. The licence file is GPL-3.0. This snapshot last saw a push on 2026-09-22. ![Stars](https://img.shields.io/github/stars/aquasecurity/cloudsploit?style=flat-square&label=%E2%AD%90)
- [Pacu](https://github.com/RhinoSecurityLabs/pacu) - An Amazon Web Services exploitation framework for testing the security of AWS environments. Also listed in Awesome Craft Cybersecurity. Use only on accounts you own or have permission to test. ![Stars](https://img.shields.io/github/stars/RhinoSecurityLabs/pacu?style=flat-square&label=%E2%AD%90)
- [Policy Sentry](https://github.com/salesforce/policy_sentry) - A generator for IAM least-privilege policies. ![Stars](https://img.shields.io/github/stars/salesforce/policy_sentry?style=flat-square&label=%E2%AD%90)
- [Prowler](https://github.com/prowler-cloud/prowler) - An open-source cloud security tool that automates security and compliance checks across cloud environments, including AWS. This repository hosts Prowler OSS, the CLI and local server. Also listed in Awesome Craft Cybersecurity. ![Stars](https://img.shields.io/github/stars/prowler-cloud/prowler?style=flat-square&label=%E2%AD%90)
- [ScoutSuite](https://github.com/nccgroup/ScoutSuite) - A multi-cloud security auditing tool. The licence file is GPL-2.0. This snapshot last saw a push on 2024-05-10. Stale: last push 2025-09-23, more than 12 months before 2026-11-30. ![Stars](https://img.shields.io/github/stars/nccgroup/ScoutSuite?style=flat-square&label=%E2%AD%90)
- [Steampipe](https://github.com/turbot/steampipe) - A tool for live-querying APIs, services and more with SQL, without requiring a database. The licence file is AGPL-3.0. ![Stars](https://img.shields.io/github/stars/turbot/steampipe?style=flat-square&label=%E2%AD%90)

## Learning and documentation

Official sample repositories and operational guides. The EKS Best Practices guide uses a Creative Commons content licence rather than a software licence, which is flagged in the entry.

- [AWS CDK examples](https://github.com/aws-samples/aws-cdk-examples) - Example projects that use the AWS CDK. ![Stars](https://img.shields.io/github/stars/aws-samples/aws-cdk-examples?style=flat-square&label=%E2%AD%90)
- [AWS documentation SDK examples](https://github.com/awsdocs/aws-doc-sdk-examples) - Code examples used in the AWS documentation, AWS SDK developer guides and related material. ![Stars](https://img.shields.io/github/stars/awsdocs/aws-doc-sdk-examples?style=flat-square&label=%E2%AD%90)
- [EKS Best Practices](https://github.com/aws/aws-eks-best-practices) - A best-practices guide for day-2 Amazon EKS operations, covering operational excellence, security, reliability, performance efficiency and cost optimisation. The licence file is CC BY-SA 4.0, a content licence rather than an OSI-approved software licence; GitHub reports no standard SPDX identifier at the repository root. ![Stars](https://img.shields.io/github/stars/aws/aws-eks-best-practices?style=flat-square&label=%E2%AD%90)

## Related lists

Other lists in the Awesome Craft series:

- [Awesome Craft](https://github.com/EdisonTKPcom/Awesome-Craft) - A curated list of open-source, self-hostable alternatives to popular SaaS tools.
- [Awesome Craft 3DPrinting](https://github.com/EdisonTKPcom/Awesome-Craft-3DPrinting) - A curated list of open-source 3D printing tools, including slicers, firmware, printer hosts, CAD and model tools, mesh repair, printer designs, resin tools and AI print-failure detection.
- [Awesome Craft Agents](https://github.com/EdisonTKPcom/Awesome-Craft-Agents) - A curated list of open-source chat apps, coding agents, code editors, self-hosted agent bots, multi-agent orchestration, agent tools for computer use and scraping, security agents, workflow automation and image-generation UIs.
- [Awesome Craft AI](https://github.com/EdisonTKPcom/Awesome-Craft-AI) - A curated list of open-source, self-hostable AI runtimes, servers, Hugging Face libraries and related infrastructure.
- [Awesome Craft Azure](https://github.com/EdisonTKPcom/Awesome-Craft-Azure) - A curated list of open-source tools for Microsoft Azure, including official SDKs and CLIs, Bicep and ARM tooling, Terraform and Pulumi providers, AKS and container tools, Functions and local emulators, cost and security tooling and learning material.
- [Awesome Craft Bitcoin](https://github.com/EdisonTKPcom/Awesome-Craft-Bitcoin) - A curated list of open-source Bitcoin full nodes, Lightning implementations, wallets, libraries, explorers, hardware-wallet firmware and self-hosted node operating systems.
- [Awesome Craft BSC](https://github.com/EdisonTKPcom/Awesome-Craft-BSC) - A curated list of verified open-source clients, SDKs, dev tools and protocol code for BNB Smart Chain and opBNB.
- [Awesome Craft Canva](https://github.com/EdisonTKPcom/Awesome-Craft-Canva) - A curated list of open-source tools in the Canva ecosystem, including official Apps SDK and Connect API starter kits, Canva CLI and n8n tooling, agent skills and MCP clients, community Connect API integrations, and open-source design editors, canvas libraries and programmatic graphics tools.
- [Awesome Craft ClickUp](https://github.com/EdisonTKPcom/Awesome-Craft-ClickUp) - A curated list of open-source ClickUp tools, including API clients, CLIs, MCP servers and self-hosted project-management alternatives.
- [Awesome Craft CodeGen](https://github.com/EdisonTKPcom/Awesome-Craft-CodeGen) - A curated list of open-source code-generation tools, including open code models, DeepSeek models and tooling, coding harnesses, app and UI generators, IDE assistants, review and test generators, local serving, benchmarks and prompt collections.
- [Awesome Craft Copilot](https://github.com/EdisonTKPcom/Awesome-Craft-Copilot) - A curated list of open-source tools for Microsoft 365 Copilot, including the Agents Toolkit, declarative agents, Copilot Studio, Graph connectors, the Agents SDK, samples and prompt libraries.
- [Awesome Craft Creative](https://github.com/EdisonTKPcom/Awesome-Craft-Creative) - A curated list of open-source creative apps, including the storytold Craft App Suite and tools for photo, video, animation, 3D, audio and design.
- [Awesome Craft CUDA](https://github.com/EdisonTKPcom/Awesome-Craft-CUDA) - A curated list of open-source CUDA and GPU-programming tools, including NVIDIA open libraries and samples, kernel DSLs and compilers, attention and LLM kernels, Python GPU computing, profiling and debugging, portability projects, containers and cluster tools, and learning material.
- [Awesome Craft Cybersecurity](https://github.com/EdisonTKPcom/Awesome-Craft-Cybersecurity) - A curated list of open-source cybersecurity tools, including recon and scanning, web app testing, vulnerability and secrets scanning, SIEM and detection, network monitoring and IDS, cloud and container security, forensics, threat intelligence and AI security.
- [Awesome Craft Databricks](https://github.com/EdisonTKPcom/Awesome-Craft-Databricks) - A curated list of open-source tools in the Databricks ecosystem, including Apache Spark and Delta Lake, Unity Catalog, MLflow, Mosaic training libraries, official SDKs and CLIs, SQL connectors, Terraform and dbt tooling, Databricks Labs utilities, and lakehouse interop projects.
- [Awesome Craft DeepSeek](https://github.com/EdisonTKPcom/Awesome-Craft-DeepSeek) - A curated list of official DeepSeek repositories and open-source harnesses, serving engines, eval tools and fine-tuning stacks that work with DeepSeek models.
- [Awesome Craft DesignSystem](https://github.com/EdisonTKPcom/Awesome-Craft-DesignSystem) - A curated list of open-source design-system tools, including design editors and Figma alternatives, component libraries, company design systems, design tokens, documentation workshops, Figma API and MCP tools, AI design-to-code agents and accessibility linters.
- [Awesome Craft DevOps](https://github.com/EdisonTKPcom/Awesome-Craft-DevOps) - A curated list of open-source, self-hostable alternatives to popular DevOps and hosting SaaS tools.
- [Awesome Craft DNA](https://github.com/EdisonTKPcom/Awesome-Craft-DNA) - A curated list of open-source tools for DNA, genomics and synthetic biology.
- [Awesome Craft Dynamics365](https://github.com/EdisonTKPcom/Awesome-Craft-Dynamics365) - A curated list of open-source tools for Microsoft Dynamics 365, Dataverse and Power Platform, including admin toolboxes, PCF controls, CLI and ALM, SDKs, testing, starter kits and data migration.
- [Awesome Craft Ethereum](https://github.com/EdisonTKPcom/Awesome-Craft-Ethereum) - A curated list of verified open-source Ethereum clients, SDKs, dev frameworks, wallets and security tools.
- [Awesome Craft EV](https://github.com/EdisonTKPcom/Awesome-Craft-EV) - A curated list of open-source software and hardware for electric vehicles and charging.
- [Awesome Craft GCP](https://github.com/EdisonTKPcom/Awesome-Craft-GCP) - A curated list of open-source tools for Google Cloud, including official client libraries, Terraform and Pulumi providers, the Cloud Foundation Toolkit, GKE and container tools, local emulators, Functions Framework and Cloud Run samples, data and BigQuery tools, Vertex AI and MCP tooling, security and FinOps utilities and learning material.
- [Awesome Craft Gemini](https://github.com/EdisonTKPcom/Awesome-Craft-Gemini) - A curated list of open-source tools around Google Gemini and NotebookLM, including official CLIs and SDKs, cookbooks, the Agent Development Kit, NotebookLM alternatives, podcast generators and unofficial NotebookLM tooling.
- [Awesome Craft GitHub](https://github.com/EdisonTKPcom/Awesome-Craft-GitHub) - A curated list of open-source tools for GitHub and GitHub Copilot, including the gh CLI and extensions, GitHub Actions, Octokit SDKs, the GitHub MCP server, Copilot SDK and CLI, prompt collections, Copilot alternatives, Probot apps, self-hosted runners and GitHub Pages tooling.
- [Awesome Craft GTA6](https://github.com/EdisonTKPcom/Awesome-Craft-GTA6) - A curated list of open-source tools around Grand Theft Auto, centred on the GTA V and RAGE-engine ecosystem that later GTA VI PC tooling may build on, including script hooks and SDKs, FiveM and roleplay frameworks, RAGE asset tools, map and data projects, loaders and learning material.
- [Awesome Craft Hardware](https://github.com/EdisonTKPcom/Awesome-Craft-Hardware) - A curated list of open-source tools for PCB, FPGA, ASIC and chip design.
- [Awesome Craft HomeRobot](https://github.com/EdisonTKPcom/Awesome-Craft-HomeRobot) - A curated list of open-source home robots, centred on robot vacuums, including open vacuum builds, cloud-free firmware and local control for vacuums you own, Home Assistant integrations and map cards, ROS 2 home navigation, mobile manipulators and lawn-mower robots.
- [Awesome Craft Hyperliquid](https://github.com/EdisonTKPcom/Awesome-Craft-Hyperliquid) - A curated list of verified open-source SDKs, node tools, analytics and community libraries for the Hyperliquid ecosystem.
- [Awesome Craft Hyperloop](https://github.com/EdisonTKPcom/Awesome-Craft-Hyperloop) - A curated list of open-source hyperloop student-pod software, control and BMS firmware, levitation and propulsion models, and related simulation tools.
- [Awesome Craft ImageGen](https://github.com/EdisonTKPcom/Awesome-Craft-ImageGen) - A curated list of open-source image generation tools, including open models, local UIs, libraries, LoRA trainers, ControlNet and editing, upscaling, ComfyUI node packs, and serving and acceleration.
- [Awesome Craft Jarvis](https://github.com/EdisonTKPcom/Awesome-Craft-Jarvis) - A curated list of open-source tools to run a personal JARVIS-style AI assistant locally, including dashboards, agent runtimes, voice, MCP connections and memory.
- [Awesome Craft macOS](https://github.com/EdisonTKPcom/Awesome-Craft-macOS) - A curated list of open-source macOS apps and tools, including window managers, menu bar utilities, launchers, package managers, terminals, system utilities, media tools, virtualization, Swift development and privacy tools.
- [Awesome Craft Malaysia](https://github.com/EdisonTKPcom/Awesome-Craft-Malaysia) - A curated list of open-source tools useful to Malaysian SMEs, with verified MyInvois support called out separately.
- [Awesome Craft Mars](https://github.com/EdisonTKPcom/Awesome-Craft-Mars) - A curated list of open-source tools and open data for Mars missions and settlement planning.
- [Awesome Craft Microsoft365](https://github.com/EdisonTKPcom/Awesome-Craft-Microsoft365) - A curated list of open-source tools for Microsoft 365, including Microsoft Graph SDKs and CLI, PnP tooling, Teams and SharePoint development, identity and Exchange utilities, and community samples.
- [Awesome Craft Monday](https://github.com/EdisonTKPcom/Awesome-Craft-Monday) - A curated list of open-source monday.com tools, including official SDKs and CLIs, the apps framework and examples, MCP servers, integrations, and self-hosted board and project-management alternatives.
- [Awesome Craft Neuralink](https://github.com/EdisonTKPcom/Awesome-Craft-Neuralink) - A curated list of open-source tools adjacent to intracortical brain-computer interfaces, including spike sorting, neural decoding, data standards and open recording hardware.
- [Awesome Craft Neuro](https://github.com/EdisonTKPcom/Awesome-Craft-Neuro) - A curated list of open-source tools for brain-computer interfaces, electrophysiology and neurotechnology.
- [Awesome Craft Notion](https://github.com/EdisonTKPcom/Awesome-Craft-Notion) - A curated list of open-source Notion tools, including official SDKs, MCP servers, exporters, renderers and self-hosted wiki and workspace alternatives.
- [Awesome Craft PersonalFinance](https://github.com/EdisonTKPcom/Awesome-Craft-PersonalFinance) - A curated list of open-source personal-finance tools, including budgeting and money trackers, plain-text and double-entry bookkeeping, investment and portfolio trackers, mortgage and housing calculators, shared expenses, tax helpers and rental management.
- [Awesome Craft QuantumComputing](https://github.com/EdisonTKPcom/Awesome-Craft-QuantumComputing) - A curated list of open-source quantum computing tools, including SDKs, simulators, compilers, error-correction libraries, quantum chemistry packages and learning repositories.
- [Awesome Craft Robotics](https://github.com/EdisonTKPcom/Awesome-Craft-Robotics) - A curated list of open-source robotics software and hardware, including Microduck, Unitree SDKs, open humanoids, arms, simulation and middleware.
- [Awesome Craft Salesforce](https://github.com/EdisonTKPcom/Awesome-Craft-Salesforce) - A curated list of open-source tools for Salesforce development, including CLI and DX tools, Lightning Web Components, Apex frameworks, DevOps and CI, data tools, client libraries and AI integrations.
- [Awesome Craft SAP](https://github.com/EdisonTKPcom/Awesome-Craft-SAP) - A curated list of open-source tools for SAP landscapes, including ABAP tooling, CAP plugins, OpenUI5 and Fiori tools, BTP SDKs, connectors, testing, CI/CD and community samples.
- [Awesome Craft SecondBrain](https://github.com/EdisonTKPcom/Awesome-Craft-SecondBrain) - A curated list of open-source tools for a personal second brain, including knowledge apps, LLM memory layers, RAG over notes, capture tools, MCP servers and knowledge graphs.
- [Awesome Craft Solana](https://github.com/EdisonTKPcom/Awesome-Craft-Solana) - A curated list of verified open-source Solana clients, SDKs, frameworks, explorers and program libraries.
- [Awesome Craft Space](https://github.com/EdisonTKPcom/Awesome-Craft-Space) - A curated list of open-source tools for spaceflight and rockets, covering orbit simulation, telemetry, launch data and more.
- [Awesome Craft Spark](https://github.com/EdisonTKPcom/Awesome-Craft-Spark) - A curated list of open-source natural-language prompt-to-app builders in the spirit of the retired GitHub Spark, including local and in-browser builders, self-hosted builder platforms, artifact and UI generators, archived legacy generators, and the sandboxes and runtimes they run on.
- [Awesome Craft Starlink](https://github.com/EdisonTKPcom/Awesome-Craft-Starlink) - A curated list of open-source tools for Starlink and other LEO satellite internet systems.
- [Awesome Craft Steam](https://github.com/EdisonTKPcom/Awesome-Craft-Steam) - A curated list of open-source tools around the Steam platform and PC gaming, including Proton and Wine compatibility, Steam Deck and SteamOS, library tools, Steamworks wrappers, the Steam Web API, dedicated servers, workshop modding and overlays.
- [Awesome Craft UFO](https://github.com/EdisonTKPcom/Awesome-Craft-UFO) - A curated list of open-source tools for sky observation and UAP-related data work, including all-sky cameras, meteor and fireball detection, aircraft and satellite identification, and planetarium software.
- [Awesome Craft Video](https://github.com/EdisonTKPcom/Awesome-Craft-Video) - A curated list of open-source video-making tools, including programmatic video, short-video automation, captions, FFmpeg tooling, cutting and assembly, screen recording and motion-graphics runtimes.
- [Awesome Craft VideoGen](https://github.com/EdisonTKPcom/Awesome-Craft-VideoGen) - A curated list of open-source video generation tools, including open text-to-video and image-to-video models, portrait animation, ComfyUI video workflows, video LoRA training, interpolation and upscaling, acceleration and evaluation.
- [Awesome Craft Web3](https://github.com/EdisonTKPcom/Awesome-Craft-Web3) - A curated list of open-source DEX protocol code, self-custody software, indexers, frameworks and Blockchain infrastructure.


## Star history

[![Star History Chart](https://api.star-history.com/chart?repos=EdisonTKPcom/Awesome-Craft-AWS&amp;type=Date)](https://www.star-history.com/#EdisonTKPcom/Awesome-Craft-AWS&Date)

## Contributing

Contributions welcome! Read the [contribution guidelines](contributing.md) first.

<div align="center">

If this list helped you find a tool, give it a ⭐ so others can find it.

</div>
