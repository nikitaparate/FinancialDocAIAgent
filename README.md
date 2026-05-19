# EdgarAgent 🚧 Work in progress

> Agentic RAG system for SEC filing analysis using AWS and LangGraph.

## Status
Actively building — daily commits.

## Data
SEC filings sourced from [PleIAs/SEC](https://huggingface.co/datasets/PleIAs/SEC) dataset. 
Using 2024 filings in parquet format.

## Stack
- FastAPI + LangGraph
- AWS Bedrock, S3, RDS (pgvector), DynamoDB
- Terraform
- CI/CD via GitHub Actions