---
title: "Studio Lambda | FastAPI architecture and deployment on AWS"
description: "How Luca Atella separated application logic, persistence and runtime in a Python backend using FastAPI, DynamoDB, S3 and AWS Lambda."
image: "assets/images/case-studies/cloud-portable-fleet-platform/studio-lambda-production.png"
image_alt: "Studio Lambda production architecture on AWS"
schema_type: "TechArticle"
---

# Studio Lambda · Python backend architecture on AWS

From March to June 2026, I attended [MT Academy’s](https://mtacademy.regione.basilicata.it/) **AI & Cloud Architecting on AWS** programme. As part of the programme, I worked with [Studio Lambda](https://studiolambda.net/) on its fleet management application. I designed the architecture, built the backend and frontend and deployed the system on AWS. **Fifty employees now use it to manage 15 shared vehicles.**

## Defining the scope of the release

My initial design separated fleet management from vehicle data collection. Studio Lambda prioritised the management application. I designed its APIs and persistence layer to work independently of a telemetry feed. Tracker integration remained a proposal.

## Separating application logic from AWS services

The backend runs as a web service under Uvicorn locally and on AWS Lambda in production. I kept one FastAPI application and isolated environment-specific behaviour in the components that handle HTTP requests, persistence and file storage.

I built the frontend with React and TypeScript. The backend uses Pydantic for API data validation and JWT for authentication.

## Persistence contracts and adapters

I defined data access operations through Python interfaces using `Protocol`. Application services depend on those interfaces. Repository implementations translate operations into DynamoDB calls and receive table settings through `DynamoDbConfig`.

For files I defined a separate contract, `ReceiptPhotoStorage`. The `S3ReceiptPhotoStorage` adapter handles communication with the storage service. I use S3-compatible MinIO locally and Amazon S3 in production. I configure the endpoint for each environment without changing the service that requests the write.

## Production architecture

The browser downloads the React frontend through CloudFront and sends requests to the FastAPI endpoints. On AWS Lambda, Mangum translates events to ASGI. The backend uses DynamoDB for application data and S3 for files.

![CloudFront serves the React frontend from S3. The browser calls the FastAPI endpoints on AWS Lambda, which access DynamoDB and S3.](../../assets/images/case-studies/cloud-portable-fleet-platform/studio-lambda-production.png)

---

## Local execution and production deployment

Docker Compose runs DynamoDB Local and MinIO during development. For releases, I package the backend as a container image, publish it to Amazon ECR and deploy it to AWS Lambda.

I defined infrastructure in CloudFormation, configured logging in CloudWatch and automated deployment, administrator account initialization and log inspection with Bash scripts.

## Verifying API permissions

Downloading a report involves two decisions. The application identifies the caller and determines whether that caller may access the specific document. To isolate the second decision, the FastAPI router tests use a simulated application service and vary the caller’s identity and role.

| Trip report request | Observed local result |
| --- | --- |
| A user requests their own report | HTTP 200, PDF document |
| An administrator requests another user’s report | HTTP 200, PDF document |
| A regular user requests another user’s report | HTTP 403, access denied |

All three cases passed locally. For successful responses, the tests check both the content type and the PDF file header. These checks cover API behaviour with simulated data. AWS permissions and production persistence require separate verification.

## Portability and maintenance costs

The repository layer requires maintaining both contracts and implementations. In return, changes to table configuration stay within the persistence layer. The same application logic runs locally and on AWS.

I verified the architecture in these two environments. Replacing DynamoDB with another database would require new adapters, data migration and checks that operations retain their semantics.

## Presentation { #presentation }

On **21 May 2026** I presented the project at an MT Academy event at the [Casa delle Tecnologie Emergenti in Matera](https://www.ctematera.it/).

[More talks and presentations](../../index.md#talks-presentations)

**Designing a backend or considering a migration?** Let’s discuss API constraints, infrastructure dependencies and deployment requirements.

[Email me](mailto:info@atellaluca.com?subject=Studio%20Lambda){ .md-button .md-button--primary } [Other ways to reach me](../../contact.md)
