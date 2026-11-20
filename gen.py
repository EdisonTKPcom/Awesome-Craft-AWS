#!/usr/bin/env python3
import csv
import urllib.parse as U
from pathlib import Path

ROOT = Path(__file__).resolve().parent
S = {}
for r in csv.reader((ROOT / "stats.tsv").open(), delimiter="\t"):
    stars = int(r[1]) if len(r) > 1 and r[1] != "" else None
    forks = int(r[2]) if len(r) > 2 and r[2] != "" else None
    lic = r[3] if len(r) > 3 and r[3] else "none"
    if lic.lower() in ("not specified", "unknown"):
        lic = "none"
    S[r[0]] = {
        "stars": stars,
        "forks": forks,
        "lic": lic,
        "lang": r[4] if len(r) > 4 and r[4] else "none",
        "push": r[5] if len(r) > 5 else "",
        "archived": (r[6] == "1") if len(r) > 6 else False,
    }

LICNAME = {"NOASSERTION": "Custom", "none": "None", "OTHER": "Custom"}
AS = "2026-11-20"
ACTIVE_SINCE = "2026-10-21"

RELATED_ALL = [
    ('Awesome Craft', 'Awesome-Craft', 'A curated list of open-source, self-hostable alternatives to popular SaaS tools.'),
    ('Awesome Craft 3DPrinting', 'Awesome-Craft-3DPrinting', 'A curated list of open-source 3D printing tools, including slicers, firmware, printer hosts, CAD and model tools, mesh repair, printer designs, resin tools and AI print-failure detection.'),
    ('Awesome Craft Agents', 'Awesome-Craft-Agents', 'A curated list of open-source chat apps, coding agents, code editors, self-hosted agent bots, multi-agent orchestration, agent tools for computer use and scraping, security agents, workflow automation and image-generation UIs.'),
    ('Awesome Craft AI', 'Awesome-Craft-AI', 'A curated list of open-source, self-hostable AI runtimes, servers, Hugging Face libraries and related infrastructure.'),
    ('Awesome Craft AWS', 'Awesome-Craft-AWS', 'A curated list of open-source tools for Amazon Web Services, including official SDKs and CLIs, infrastructure as code, local emulators, EKS and container tools, serverless frameworks, AI tooling, cost and FinOps utilities, security posture tools and learning material.'),
    ('Awesome Craft Azure', 'Awesome-Craft-Azure', 'A curated list of open-source tools for Microsoft Azure, including official SDKs and CLIs, Bicep and ARM tooling, Terraform and Pulumi providers, AKS and container tools, Functions and local emulators, cost and security tooling and learning material.'),
    ('Awesome Craft BSC', 'Awesome-Craft-BSC', 'A curated list of verified open-source clients, SDKs, dev tools and protocol code for BNB Smart Chain and opBNB.'),
    ('Awesome Craft CodeGen', 'Awesome-Craft-CodeGen', 'A curated list of open-source code-generation tools, including open code models, DeepSeek models and tooling, coding harnesses, app and UI generators, IDE assistants, review and test generators, local serving, benchmarks and prompt collections.'),
    ('Awesome Craft Copilot', 'Awesome-Craft-Copilot', 'A curated list of open-source tools for Microsoft 365 Copilot, including the Agents Toolkit, declarative agents, Copilot Studio, Graph connectors, the Agents SDK, samples and prompt libraries.'),
    ('Awesome Craft Creative', 'Awesome-Craft-Creative', 'A curated list of open-source creative apps, including the storytold Craft App Suite and tools for photo, video, animation, 3D, audio and design.'),
    ('Awesome Craft CUDA', 'Awesome-Craft-CUDA', 'A curated list of open-source CUDA and GPU-programming tools, including NVIDIA open libraries and samples, kernel DSLs and compilers, attention and LLM kernels, Python GPU computing, profiling and debugging, portability projects, containers and cluster tools, and learning material.'),
    ('Awesome Craft Cybersecurity', 'Awesome-Craft-Cybersecurity', 'A curated list of open-source cybersecurity tools, including recon and scanning, web app testing, vulnerability and secrets scanning, SIEM and detection, network monitoring and IDS, cloud and container security, forensics, threat intelligence and AI security.'),
    ('Awesome Craft DeepSeek', 'Awesome-Craft-DeepSeek', 'A curated list of official DeepSeek repositories and open-source harnesses, serving engines, eval tools and fine-tuning stacks that work with DeepSeek models.'),
    ('Awesome Craft DesignSystem', 'Awesome-Craft-DesignSystem', 'A curated list of open-source design-system tools, including design editors and Figma alternatives, component libraries, company design systems, design tokens, documentation workshops, Figma API and MCP tools, AI design-to-code agents and accessibility linters.'),
    ('Awesome Craft DevOps', 'Awesome-Craft-DevOps', 'A curated list of open-source, self-hostable alternatives to popular DevOps and hosting SaaS tools.'),
    ('Awesome Craft DNA', 'Awesome-Craft-DNA', 'A curated list of open-source tools for DNA, genomics and synthetic biology.'),
    ('Awesome Craft Dynamics365', 'Awesome-Craft-Dynamics365', 'A curated list of open-source tools for Microsoft Dynamics 365, Dataverse and Power Platform, including admin toolboxes, PCF controls, CLI and ALM, SDKs, testing, starter kits and data migration.'),
    ('Awesome Craft Ethereum', 'Awesome-Craft-Ethereum', 'A curated list of verified open-source Ethereum clients, SDKs, dev frameworks, wallets and security tools.'),
    ('Awesome Craft EV', 'Awesome-Craft-EV', 'A curated list of open-source software and hardware for electric vehicles and charging.'),
    ('Awesome Craft GCP', 'Awesome-Craft-GCP', 'A curated list of open-source tools for Google Cloud, including official client libraries, Terraform and Pulumi providers, the Cloud Foundation Toolkit, GKE and container tools, local emulators, Functions Framework and Cloud Run samples, data and BigQuery tools, Vertex AI and MCP tooling, security and FinOps utilities and learning material.'),
    ('Awesome Craft Gemini', 'Awesome-Craft-Gemini', 'A curated list of open-source tools around Google Gemini and NotebookLM, including official CLIs and SDKs, cookbooks, the Agent Development Kit, NotebookLM alternatives, podcast generators and unofficial NotebookLM tooling.'),
    ('Awesome Craft GitHub', 'Awesome-Craft-GitHub', 'A curated list of open-source tools for GitHub and GitHub Copilot, including the gh CLI and extensions, GitHub Actions, Octokit SDKs, the GitHub MCP server, Copilot SDK and CLI, prompt collections, Copilot alternatives, Probot apps, self-hosted runners and GitHub Pages tooling.'),
    ('Awesome Craft GTA6', 'Awesome-Craft-GTA6', 'A curated list of open-source tools around Grand Theft Auto, centred on the GTA V and RAGE-engine ecosystem that later GTA VI PC tooling may build on, including script hooks and SDKs, FiveM and roleplay frameworks, RAGE asset tools, map and data projects, loaders and learning material.'),
    ('Awesome Craft Hardware', 'Awesome-Craft-Hardware', 'A curated list of open-source tools for PCB, FPGA, ASIC and chip design.'),
    ('Awesome Craft Hyperliquid', 'Awesome-Craft-Hyperliquid', 'A curated list of verified open-source SDKs, node tools, analytics and community libraries for the Hyperliquid ecosystem.'),
    ('Awesome Craft ImageGen', 'Awesome-Craft-ImageGen', 'A curated list of open-source image generation tools, including open models, local UIs, libraries, LoRA trainers, ControlNet and editing, upscaling, ComfyUI node packs, and serving and acceleration.'),
    ('Awesome Craft Jarvis', 'Awesome-Craft-Jarvis', 'A curated list of open-source tools to run a personal JARVIS-style AI assistant locally, including dashboards, agent runtimes, voice, MCP connections and memory.'),
    ('Awesome Craft macOS', 'Awesome-Craft-macOS', 'A curated list of open-source macOS apps and tools, including window managers, menu bar utilities, launchers, package managers, terminals, system utilities, media tools, virtualization, Swift development and privacy tools.'),
    ('Awesome Craft Malaysia', 'Awesome-Craft-Malaysia', 'A curated list of open-source tools useful to Malaysian SMEs, with verified MyInvois support called out separately.'),
    ('Awesome Craft Mars', 'Awesome-Craft-Mars', 'A curated list of open-source tools and open data for Mars missions and settlement planning.'),
    ('Awesome Craft Microsoft365', 'Awesome-Craft-Microsoft365', 'A curated list of open-source tools for Microsoft 365, including Microsoft Graph SDKs and CLI, PnP tooling, Teams and SharePoint development, identity and Exchange utilities, and community samples.'),
    ('Awesome Craft Neuro', 'Awesome-Craft-Neuro', 'A curated list of open-source tools for brain-computer interfaces, electrophysiology and neurotechnology.'),
    ('Awesome Craft Robotics', 'Awesome-Craft-Robotics', 'A curated list of open-source robotics software and hardware, including Microduck, Unitree SDKs, open humanoids, arms, simulation and middleware.'),
    ('Awesome Craft Salesforce', 'Awesome-Craft-Salesforce', 'A curated list of open-source tools for Salesforce development, including CLI and DX tools, Lightning Web Components, Apex frameworks, DevOps and CI, data tools, client libraries and AI integrations.'),
    ('Awesome Craft SAP', 'Awesome-Craft-SAP', 'A curated list of open-source tools for SAP landscapes, including ABAP tooling, CAP plugins, OpenUI5 and Fiori tools, BTP SDKs, connectors, testing, CI/CD and community samples.'),
    ('Awesome Craft SecondBrain', 'Awesome-Craft-SecondBrain', 'A curated list of open-source tools for a personal second brain, including knowledge apps, LLM memory layers, RAG over notes, capture tools, MCP servers and knowledge graphs.'),
    ('Awesome Craft Solana', 'Awesome-Craft-Solana', 'A curated list of verified open-source Solana clients, SDKs, frameworks, explorers and program libraries.'),
    ('Awesome Craft Space', 'Awesome-Craft-Space', 'A curated list of open-source tools for spaceflight and rockets, covering orbit simulation, telemetry, launch data and more.'),
    ('Awesome Craft Starlink', 'Awesome-Craft-Starlink', 'A curated list of open-source tools for Starlink and other LEO satellite internet systems.'),
    ('Awesome Craft Steam', 'Awesome-Craft-Steam', 'A curated list of open-source tools around the Steam platform and PC gaming, including Proton and Wine compatibility, Steam Deck and SteamOS, library tools, Steamworks wrappers, the Steam Web API, dedicated servers, workshop modding and overlays.'),
    ('Awesome Craft Video', 'Awesome-Craft-Video', 'A curated list of open-source video-making tools, including programmatic video, short-video automation, captions, FFmpeg tooling, cutting and assembly, screen recording and motion-graphics runtimes.'),
    ('Awesome Craft VideoGen', 'Awesome-Craft-VideoGen', 'A curated list of open-source video generation tools, including open text-to-video and image-to-video models, portrait animation, ComfyUI video workflows, video LoRA training, interpolation and upscaling, acceleration and evaluation.'),
    ('Awesome Craft Web3', 'Awesome-Craft-Web3', 'A curated list of open-source DEX protocol code, self-custody software, indexers, frameworks and Blockchain infrastructure.'),
]

TITLE = "Awesome Craft AWS"
SLUG = "Awesome-Craft-AWS"
TAGLINE = "A curated list of open-source tools for Amazon Web Services, including official SDKs and CLIs, infrastructure as code, local emulators, EKS and container tools, serverless frameworks, AI tooling, cost and FinOps utilities, security posture tools and learning material."
SVG = "craft-aws.svg"
SVG_ALT = "Pixel-art amber rack-room with server stacks, infrastructure blocks and a cost ledger on a workbench, labelled CRAFT AWS"
LEAD = (
    "Amazon Web Services itself is a proprietary cloud platform and is not an entry. This list covers open-source "
    "SDKs, CLIs, infrastructure-as-code tools, local emulators, container and Kubernetes tooling, serverless "
    "frameworks, AI helpers, FinOps and security tools, and learning material that target AWS. Descriptions come "
    "from each project's own README. Offensive security tools are marked for authorized testing only. AWS Copilot "
    "CLI reached end-of-support on 12 June 2026 and its repository is archived, so it is not listed. General "
    "DevOps platforms such as Terraform itself are listed in Awesome Craft DevOps; this list keeps the AWS "
    "provider and modules. Every GitHub entry below was checked on 2026-11-20."
)

LICENCE_NOTE = (
    "Read each project licence before you use it. Mixed-licence repositories, non-OSI licences, source-available "
    "or open-core projects, and tools that depend on proprietary AWS APIs or accounts are flagged in the entry text."
)

C = [
    (
        "Official SDKs and CLIs",
        None,
        [
            (
                "AWS Amplify Backend",
                "aws-amplify/amplify-backend",
                "Home of the tools for Amplify's code-first (Gen 2) backend-building experience, which lets you author frontend and backend definitions in TypeScript, with a file convention and Git branch-based environments",
            ),
            (
                "AWS Amplify JavaScript Library",
                "aws-amplify/amplify-js",
                "A declarative JavaScript library for frontend and mobile developers building cloud-enabled applications. The README states that only v5.x and v6.x are actively supported, and that versions v4 and below are deprecated",
            ),
            (
                "AWS CDK",
                "aws/aws-cdk",
                "The AWS Cloud Development Kit, a framework for defining cloud infrastructure in code",
            ),
            (
                "AWS CLI",
                "aws/aws-cli",
                "The universal command line interface for Amazon Web Services. The licence file is Apache-2.0; GitHub reports no standard SPDX identifier at the repository root",
            ),
            (
                "AWS SAM CLI",
                "aws/aws-sam-cli",
                "A CLI for building, testing, debugging and deploying serverless applications that use the AWS Serverless Application Model",
            ),
            (
                "AWS SDK for .NET",
                "aws/aws-sdk-net",
                "The official AWS SDK for .NET",
            ),
            (
                "AWS SDK for Go V2",
                "aws/aws-sdk-go-v2",
                "The AWS SDK for the Go programming language, version 2",
            ),
            (
                "AWS SDK for Java V2",
                "aws/aws-sdk-java-v2",
                "The official AWS SDK for Java, version 2",
            ),
            (
                "AWS SDK for JavaScript V3",
                "aws/aws-sdk-js-v3",
                "The modular AWS SDK for JavaScript, version 3",
            ),
            (
                "AWS SDK for PHP",
                "aws/aws-sdk-php",
                "The official AWS SDK for PHP",
            ),
            (
                "AWS SDK for Python (Boto3)",
                "boto/boto3",
                "The AWS SDK for Python",
            ),
            (
                "AWS SDK for Ruby",
                "aws/aws-sdk-ruby",
                "The official AWS SDK for Ruby",
            ),
            (
                "AWS SDK for Rust",
                "awslabs/aws-sdk-rust",
                "The AWS SDK for the Rust programming language",
            ),
            (
                "Chalice",
                "aws/chalice",
                "A Python serverless microframework for AWS",
            ),
            (
                "Powertools for AWS Lambda (Python)",
                "aws-powertools/powertools-lambda-python",
                "A developer toolkit for implementing serverless best practices in AWS Lambda functions written in Python. The licence file is MIT-0",
            ),
            (
                "Powertools for AWS Lambda (TypeScript)",
                "aws-powertools/powertools-lambda-typescript",
                "A developer toolkit for implementing serverless best practices in AWS Lambda functions written in TypeScript. The licence file is MIT-0",
            ),
        ],
    ),
    (
        "Infrastructure as code",
        None,
        [
            (
                "CDK Nag",
                "cdklabs/cdk-nag",
                "Checks CDK applications or CloudFormation templates against best-practice rule packs",
            ),
            (
                "CloudFormation Guard",
                "aws-cloudformation/cloudformation-guard",
                "An open-source policy-as-code evaluation tool, with a domain-specific language for writing rules and validating JSON or YAML such as CloudFormation templates, Kubernetes configurations and Terraform JSON plans",
            ),
            (
                "CloudFormation Linter",
                "aws-cloudformation/cfn-lint",
                "A linter that validates AWS CloudFormation YAML and JSON templates, including resource property values and best-practice checks. The licence file is MIT-0",
            ),
            (
                "Pulumi AWS",
                "pulumi/pulumi-aws",
                "A Pulumi resource package that provides multi-language access to Amazon Web Services",
            ),
            (
                "Rain",
                "aws-cloudformation/rain",
                "A development workflow tool for working with AWS CloudFormation. The README states that Rain is deprecated and no longer actively maintained, and recommends the AWS CLI, the AWS CDK, cfn-lint and CloudFormation Guard instead. This repository is archived. This snapshot last saw a push on 2026-07-29",
            ),
            (
                "Serverless Application Model",
                "aws/serverless-application-model",
                "The AWS SAM transform, a CloudFormation macro that transforms SAM templates into CloudFormation templates",
            ),
            (
                "Terraform AWS EKS module",
                "terraform-aws-modules/terraform-aws-eks",
                "A Terraform module to create Amazon EKS resources",
            ),
            (
                "Terraform AWS provider",
                "hashicorp/terraform-provider-aws",
                "The AWS provider that lets Terraform manage AWS resources. The licence file is MPL-2.0",
            ),
            (
                "Terraform AWS VPC module",
                "terraform-aws-modules/terraform-aws-vpc",
                "A Terraform module to create AWS VPC resources",
            ),
            (
                "Terraform EKS Blueprints",
                "aws-ia/terraform-aws-eks-blueprints",
                "Terraform configurations for deploying complete Amazon EKS clusters. This snapshot last saw a push on 2026-09-24",
            ),
        ],
    ),
    (
        "Local emulators",
        None,
        [
            (
                "LocalStack",
                "localstack/localstack",
                "A local AWS cloud stack for developing and testing cloud and serverless apps offline. The licence file is Apache-2.0; the README also refers to an End-User License Agreement, and GitHub reports no standard SPDX identifier at the repository root. This repository is archived. The README states that development has moved to a unified LocalStack for AWS image that requires an account, with a free Hobby plan for non-commercial use that the authors describe as offering the same capabilities as this project. This snapshot last saw a push on 2026-03-23",
            ),
            (
                "Moto",
                "getmoto/moto",
                "A library that lets tests mock out AWS services",
            ),
        ],
    ),
    (
        "Containers and Kubernetes",
        None,
        [
            (
                "Amazon ECR Docker Credential Helper",
                "awslabs/amazon-ecr-credential-helper",
                "A credential helper for the Docker daemon that makes it easier to use Amazon Elastic Container Registry",
            ),
            (
                "Amazon ECS Container Agent",
                "aws/amazon-ecs-agent",
                "A component of Amazon Elastic Container Service that is responsible for managing containers on behalf of Amazon ECS",
            ),
            (
                "Amazon VPC CNI",
                "aws/amazon-vpc-cni-k8s",
                "A Kubernetes networking plugin that assigns Elastic Network Interfaces to pods on AWS",
            ),
            (
                "AWS Load Balancer Controller",
                "kubernetes-sigs/aws-load-balancer-controller",
                "A Kubernetes controller that provisions Elastic Load Balancers for Kubernetes applications on AWS",
            ),
            (
                "Bottlerocket",
                "bottlerocket-os/bottlerocket",
                "A Linux-based operating system designed for hosting containers. The project is dual-licensed under Apache-2.0 or MIT, at your option; GitHub reports no single SPDX identifier at the repository root",
            ),
            (
                "eksctl",
                "eksctl-io/eksctl",
                "The official CLI for Amazon EKS. The licence file is Apache-2.0; GitHub reports no standard SPDX identifier at the repository root",
            ),
            (
                "Firecracker",
                "firecracker-microvm/firecracker",
                "An open-source virtualization technology for creating and managing secure, multi-tenant container and function-based services. Its main component is a virtual machine monitor that uses the Linux Kernel Virtual Machine (KVM) to create and run microVMs",
            ),
            (
                "Karpenter",
                "kubernetes-sigs/karpenter",
                "A Kubernetes node autoscaler built for flexibility, performance and simplicity. This is the donated Karpenter core; the AWS provider is listed below as Karpenter AWS provider",
            ),
            (
                "Karpenter AWS provider",
                "aws/karpenter-provider-aws",
                "The AWS provider for Karpenter, a Kubernetes node autoscaler built for flexibility, performance and simplicity. The earlier GitHub path under the AWS organisation, previously named karpenter, now redirects here",
            ),
        ],
    ),
    (
        "Serverless frameworks",
        None,
        [
            (
                "Serverless Framework",
                "serverless/serverless",
                "A command-line tool, with YAML configuration, for deploying application code and cloud infrastructure on AWS Lambda and other managed cloud services. The README's V.4 licence section states that the V.4 npm module contains proprietary licensed software, that the original Framework source remains MIT-licensed under packages/serverless, and that the repository root licence covers the proprietary components. The README also states that V.4 requires authentication in the CLI and that non-AWS providers have been deprecated. GitHub reports no standard SPDX identifier at the repository root, where the licence file points to the Serverless customer agreement",
            ),
            (
                "SST",
                "anomalyco/sst",
                "A tool for building full-stack apps on your own infrastructure. This repository was previously published as sst/sst",
            ),
        ],
    ),
    (
        "AI tools",
        None,
        [
            (
                "Amazon Bedrock samples",
                "aws-samples/amazon-bedrock-samples",
                "Example code to help customers get started with Amazon Bedrock, covering the available foundation models. The licence file is MIT-0",
            ),
            (
                "Amazon Q Developer CLI",
                "aws/amazon-q-developer-cli",
                "An open-source terminal agent formerly shipped as Amazon Q Developer CLI. The README states that this project is no longer being actively maintained and will only receive critical security fixes, and that Amazon Q Developer CLI is now available as Kiro CLI, a closed-source product. This snapshot last saw a push on 2026-04-23",
            ),
            (
                "AWS MCP servers",
                "awslabs/mcp",
                "A suite of specialized open-source MCP servers for AWS. The README states that the Agent Toolkit for AWS is the successor to these MCP servers, plugins and skills, while this repository continues to work and accept contributions",
            ),
            (
                "Strands Agents",
                "strands-agents/harness-sdk",
                "An open-source, model-driven toolkit for building AI agents in a few lines of code, with a harness and SDKs for Python and TypeScript. This repository was previously published as strands-agents/sdk-python",
            ),
        ],
    ),
    (
        "Cost and FinOps",
        None,
        [
            (
                "Cloud Custodian",
                "cloud-custodian/cloud-custodian",
                "A rules engine for cloud security, cost optimisation and governance, with policies written in a YAML DSL that query, filter and take actions on resources",
            ),
            (
                "cloud-nuke",
                "gruntwork-io/cloud-nuke",
                "A tool for cleaning up cloud accounts by deleting (nuking) resources in them. Use only on accounts you own or have permission to change",
            ),
            (
                "Infracost",
                "infracost/infracost",
                "Cloud cost intelligence for engineers, AI coding agents and CI/CD, used to estimate infrastructure costs earlier in the workflow",
            ),
            (
                "Komiser",
                "tailwarden/komiser",
                "An open-source, cloud-agnostic resource manager for analysing and managing cloud cost, usage, security and governance, including AWS. The licence file is Elastic License 2.0, which is not OSI-approved. This snapshot last saw a push on 2026-09-10",
            ),
        ],
    ),
    (
        "Security posture",
        None,
        [
            (
                "Cartography",
                "cartography-cncf/cartography",
                "A Python tool that pulls infrastructure assets and their relationships into a Neo4j graph database. This repository was previously published as lyft/cartography and now lives under the CNCF organisation",
            ),
            (
                "CloudGoat",
                "RhinoSecurityLabs/cloudgoat",
                "A vulnerable-by-design AWS deployment tool for practising cloud security. Use only on accounts you own or have permission to test",
            ),
            (
                "CloudMapper",
                "duo-labs/cloudmapper",
                "A tool for analysing Amazon Web Services environments. This snapshot last saw a push on 2023-11-30",
            ),
            (
                "CloudSploit",
                "aquasecurity/cloudsploit",
                "An open-source project for detecting security risks and misconfigurations in cloud accounts, including AWS, Azure, Google Cloud, Oracle Cloud Infrastructure and GitHub. The licence file is GPL-3.0. This snapshot last saw a push on 2026-09-22",
            ),
            (
                "Pacu",
                "RhinoSecurityLabs/pacu",
                "An Amazon Web Services exploitation framework for testing the security of AWS environments. Also listed in Awesome Craft Cybersecurity. Use only on accounts you own or have permission to test",
            ),
            (
                "Policy Sentry",
                "salesforce/policy_sentry",
                "A generator for IAM least-privilege policies",
            ),
            (
                "Prowler",
                "prowler-cloud/prowler",
                "An open-source cloud security tool that automates security and compliance checks across cloud environments, including AWS. This repository hosts Prowler OSS, the CLI and local server. Also listed in Awesome Craft Cybersecurity",
            ),
            (
                "ScoutSuite",
                "nccgroup/ScoutSuite",
                "A multi-cloud security auditing tool. The licence file is GPL-2.0. This snapshot last saw a push on 2024-05-10",
            ),
            (
                "Steampipe",
                "turbot/steampipe",
                "A tool for live-querying APIs, services and more with SQL, without requiring a database. The licence file is AGPL-3.0",
            ),
        ],
    ),
    (
        "Learning and documentation",
        None,
        [
            (
                "AWS CDK examples",
                "aws-samples/aws-cdk-examples",
                "Example projects that use the AWS CDK",
            ),
            (
                "AWS documentation SDK examples",
                "awsdocs/aws-doc-sdk-examples",
                "Code examples used in the AWS documentation, AWS SDK developer guides and related material",
            ),
            (
                "EKS Best Practices",
                "aws/aws-eks-best-practices",
                "A best-practices guide for day-2 Amazon EKS operations, covering operational excellence, security, reliability, performance efficiency and cost optimisation. The licence file is CC BY-SA 4.0, a content licence rather than an OSI-approved software licence; GitHub reports no standard SPDX identifier at the repository root",
            ),
        ],
    ),
]

INTRO = {
    "Official SDKs and CLIs": "Official and community-maintained client libraries, CLIs and developer toolkits for talking to AWS APIs. Amazon Web Services itself is proprietary and is not listed. AWS Copilot CLI reached end-of-support on 12 June 2026 and its repository is archived, so it is not an entry.",
    "Infrastructure as code": "Tools for defining, linting and publishing AWS infrastructure as code. The core Terraform and Pulumi projects are listed in Awesome Craft DevOps; this section keeps the AWS providers, official SAM and CDK-related tools, and widely used AWS modules.",
    "Local emulators": "Tools for developing and testing AWS API behaviour without calling the live service. LocalStack's GitHub repository is the archived Apache-2.0 community tree; the current product image is account-based and is flagged in the entry.",
    "Containers and Kubernetes": "Open-source tools for running containers and Kubernetes on AWS, including EKS CLIs, the Karpenter autoscaler, Firecracker microVMs and Bottlerocket. Kubernetes itself is not repeated here.",
    "Serverless frameworks": "Frameworks for packaging and deploying serverless applications on AWS. AWS SAM CLI and Chalice are listed under Official SDKs and CLIs. Serverless Framework V.4 has a mixed licence, which is flagged in the entry.",
    "AI tools": "Open-source helpers for Amazon Bedrock, MCP servers and agent toolkits that target AWS. The README for the AWS MCP servers repository points to the Agent Toolkit for AWS as its successor. Amazon Q Developer CLI is no longer actively maintained in this tree.",
    "Cost and FinOps": "Open-source tools for estimating, inspecting and cleaning up AWS spend and unused resources. Tools that delete account resources are flagged so they are only used on accounts you own or have permission to change.",
    "Security posture": "Tools for reviewing AWS security posture, IAM policies and attack paths. Pacu and Prowler are also listed in Awesome Craft Cybersecurity. Offensive or deliberately vulnerable tools are for authorized testing only.",
    "Learning and documentation": "Official sample repositories and operational guides. The EKS Best Practices guide uses a Creative Commons content licence rather than a software licence, which is flagged in the entry.",
}

RELATED = [item for item in RELATED_ALL if item[1] != SLUG]

CATS = []
seen = set()
for n, _, _ in C:
    if n not in seen:
        CATS.append(n)
        seen.add(n)

def k(n):
    if n >= 1e6:
        return f"{n/1e6:.2f}M"
    if n >= 1000:
        return f"{n/1000:.1f}k"
    return str(n)


def anchor(n):
    return n.lower().replace(",", "").replace(" ", "-").replace(":", "")


def fact(text):
    return f'<span class="ev-fact">{text}</span>'


def estimate(text):
    return f'<span class="ev-est">{text}</span>'


def related_section():
    lines = [
        "## Related lists\n",
        "Other lists in the Awesome Craft series:\n",
    ]
    for name, repo, desc in RELATED:
        if not desc.endswith("."):
            desc += "."
        lines.append(f"- [{name}](https://github.com/EdisonTKPcom/{repo}) - {desc}")
    lines.append("")
    return "\n".join(lines) + "\n"


def item_url(repo):
    return f"https://github.com/{repo}"


def star_badge(repo):
    return f"![Stars](https://img.shields.io/github/stars/{repo}?style=flat-square&label=%E2%AD%90)"


tools = []
kind = {}
for n, _, ts in C:
    for t in ts:
        tools.append(t)
        kind[t[1]] = n

missing = [t[1] for t in tools if t[1] not in S]
if missing:
    raise SystemExit(f"missing stats for: {missing}")
repos = [t[1] for t in tools]
dupes = [repo for repo in repos if repos.count(repo) > 1]
if dupes:
    raise SystemExit(f"duplicate repos: {sorted(set(dupes))}")

# Alphabetical check within each category
for n, _, ts in C:
    names = [t[0].lower() for t in ts]
    if names != sorted(names):
        raise SystemExit(f"not alphabetical in {n}: {names}")

starred = [t for t in tools if S[t[1]]["stars"] is not None]
forked = [t for t in tools if S[t[1]]["forks"] is not None]
tot = sum(S[t[1]]["stars"] for t in starred)
forks = sum(S[t[1]]["forks"] for t in forked)
langs = sorted({S[t[1]]["lang"] for t in tools if S[t[1]]["lang"] not in ("", "none")})
dated = [t for t in tools if S[t[1]]["push"]]
active = sum(1 for t in dated if S[t[1]]["push"] >= ACTIVE_SINCE)
n_cats = len(CATS)
no_stars = [t[1] for t in tools if S[t[1]]["stars"] is None]
no_forks = [t[1] for t in tools if S[t[1]]["forks"] is None]
no_push = [t[1] for t in tools if not S[t[1]]["push"]]
archived = [t for t in tools if S[t[1]]["archived"]]

o = []
o.append(
    f"""<div align="center">

# {TITLE} [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

> {TAGLINE}

<img src="assets/{SVG}" alt="{SVG_ALT}" width="100%">

![Tools](https://img.shields.io/badge/tools-{len(tools)}-6366f1?style=for-the-badge)
[![Categories](https://img.shields.io/badge/categories-{n_cats}-0ea5e9?style=for-the-badge)](#contents)
[![Combined stars](https://img.shields.io/badge/combined_stars-{k(tot)}-f59e0b?style=for-the-badge&logo=github)](#-leaderboard)
[![Stars](https://img.shields.io/github/stars/EdisonTKPcom/{SLUG}?style=for-the-badge&color=22c55e)](https://github.com/EdisonTKPcom/{SLUG}/stargazers)
[![Last commit](https://img.shields.io/github/last-commit/EdisonTKPcom/{SLUG}?style=for-the-badge&color=ec4899)](https://github.com/EdisonTKPcom/{SLUG}/commits/main)

</div>

{LEAD}

## Contents
"""
)
o += ["- [Dashboard](#dashboard)"] + [f"- [{n}](#{anchor(n)})" for n in CATS]
o += [
    "- [Related lists](#related-lists)",
    "- [Star history](#star-history)",
]
o.append("\n## Dashboard\n")
o.append(
    f"""<style>
.ev-fact{{border-bottom:3px solid #0f172a;padding-bottom:1px}}
.ev-goal{{border-bottom:3px dashed #0f172a;padding-bottom:1px}}
.ev-est{{border-bottom:3px dotted #0f172a;padding-bottom:1px}}
</style>

<table>
<tr>
<td align="center"><h2>{fact(str(len(tools)))}</h2>listed projects</td>
<td align="center"><h2>{fact(str(n_cats))}</h2>categories</td>
<td align="center"><h2>{estimate(k(tot))}</h2>combined GitHub stars</td>
<td align="center"><h2>{estimate(k(forks))}</h2>combined forks</td>
<td align="center"><h2>{estimate(f"{active}/{len(dated)}")}</h2>pushed in the last 30 days</td>
<td align="center"><h2>{fact(str(len(langs)))}</h2>languages</td>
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

- Star counts, fork counts, licences and archived flags are {fact("FACT")} values from each project's public GitHub repository page on {AS}. The unauthenticated GitHub REST API was rate-limited on the machine that built this snapshot, so those pages were used instead of `GET /repos`.
- Last-push dates are {fact("FACT")} values from each repository's commits Atom feed on {AS}. Existence of every GitHub URL was checked with `git ls-remote`.
- Primary languages are {fact("FACT")} values from the shields.io GitHub linguist language badge on {AS}. Repositories with no detectable language are omitted from the language count.
- Combined stars ({estimate(k(tot))}) and combined forks ({estimate(k(forks))}) are {estimate("ESTIMATE")}s: the arithmetic sum of those per-repository FACT counts, with no weighting and no unique-user deduplication. A person who stars two projects is counted twice. The totals cover only repositories for which that field was counted ({len(starred)} of {len(tools)} entries for stars, {len(forked)} of {len(tools)} for forks).
- Pushed in the last 30 days ({estimate(f"{active}/{len(dated)}")}) is an {estimate("ESTIMATE")}: the number of listed entries whose FACT last-push date is on or after {ACTIVE_SINCE}. The denominator is the number of entries for which a date was counted.
- Language and category counts, and the licence badges, are {estimate("ESTIMATE")}s of FACT fields. Star badges next to each entry update live and may differ from this snapshot.
"""
)
top = sorted(starred, key=lambda t: -S[t[1]]["stars"])[:10]
mx = S[top[0][1]]["stars"]
o.append(
    '### 🏆 Leaderboard\n\nStar counts in this table are FACT values from the snapshot. The bars are only a visual scale.\n\n<table>\n<tr><th>Rank</th><th>Project</th><th>Kind</th><th align="right">Stars</th><th></th></tr>'
)
for i, t in enumerate(top, 1):
    s = S[t[1]]["stars"]
    bar = "█" * max(1, round(s / mx * 20))
    medal = ["🥇", "🥈", "🥉"][i - 1] if i < 4 else i
    o.append(
        f'<tr><td align="center">{medal}</td><td><b>{t[0]}</b></td><td>{kind[t[1]]}</td><td align="right">{fact(k(s))}</td><td><code>{bar}</code></td></tr>'
    )
o.append("</table>\n")
o.append("\n### Stars by category\n")
o.append(
    "These category totals are ESTIMATE sums of the per-repository FACT star counts.\n\n```mermaid\npie showData\n    title Combined GitHub stars by category"
)
for n in CATS:
    sub = [t for n2, _, ts in C if n2 == n for t in ts if S[t[1]]["stars"] is not None]
    o.append(f'    "{n}" : {sum(S[t[1]]["stars"] for t in sub)}')
o.append("```\n")
lc = {}
for t in tools:
    L = LICNAME.get(S[t[1]]["lic"], S[t[1]]["lic"])
    lc[L] = lc.get(L, 0) + 1
o.append(
    "### Licences\n\n"
    + " ".join(
        f"![{L}](https://img.shields.io/badge/{U.quote(str(L).replace('-', '--'))}-{c}-64748b?style=flat-square)"
        for L, c in sorted(lc.items(), key=lambda x: -x[1])
    )
    + "\n\nThese badge counts are ESTIMATE tallies of the SPDX identifier recorded for each repository. "
    + '"Custom" or "None" means GitHub could not match a standard SPDX licence. '
    + "Where a licence file in the tree could be read, the entry text names it. "
    + LICENCE_NOTE
    + "\n"
)

i = 0
while i < len(C):
    n, part, ts = C[i]
    o.append(f"## {n}\n")
    if n in INTRO:
        o.append(INTRO[n] + "\n")
    while True:
        for t in ts:
            desc = t[2]
            if not desc.endswith("."):
                desc += "."
            o.append(f"- [{t[0]}]({item_url(t[1])}) - {desc} {star_badge(t[1])}")
        o.append("")
        if i + 1 < len(C) and C[i + 1][0] == n:
            i += 1
            n, part, ts = C[i]
            continue
        break
    i += 1

o.append(related_section())
o.append(
    "## Star history\n\n"
    f"[![Star History Chart](https://api.star-history.com/chart?repos=EdisonTKPcom/{SLUG}&amp;type=Date)](https://www.star-history.com/#EdisonTKPcom/{SLUG}&Date)\n"
)
o.append(
    "## Contributing\n\nContributions welcome! Read the [contribution guidelines](contributing.md) first.\n\n"
    '<div align="center">\n\n'
    "If this list helped you find a tool, give it a ⭐ so others can find it.\n\n"
    "</div>\n"
)
(ROOT / "README.md").write_text("\n".join(o))
print(
    f"wrote README.md tools={len(tools)} stars={tot} "
    f"forks={forks} langs={len(langs)} active={active}/{len(dated)} cats={n_cats}"
)
print("no_stars", no_stars, "no_forks", no_forks, "no_push", no_push)
print("archived", [t[1] for t in archived])
for n in CATS:
    sub = [t for n2, _, ts in C if n2 == n for t in ts]
    sub_stars = sum(S[t[1]]["stars"] or 0 for t in sub)
    print(f"  {n}: {len(sub)}  stars={sub_stars}")
print("languages:", ", ".join(langs))
print("licences:", lc)
