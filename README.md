# URL Shortener

> Serverless URL shortener on AWS — FastAPI (via Mangum) running in Lambda behind API Gateway, with DynamoDB for storage. Infrastructure-as-code via AWS SAM. Free-tier friendly.

![Status](https://img.shields.io/badge/status-complete-brightgreen) ![License](https://img.shields.io/badge/license-MIT-blue) ![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&logoColor=white) ![FastAPI](https://img.shields.io/badge/FastAPI-0.x-009688?logo=fastapi&logoColor=white) ![AWS Lambda](https://img.shields.io/badge/AWS-Lambda-FF9900?logo=aws-lambda&logoColor=white) ![DynamoDB](https://img.shields.io/badge/AWS-DynamoDB-4053D6?logo=amazon-dynamodb&logoColor=white) ![SAM](https://img.shields.io/badge/AWS-SAM-232F3E?logo=amazon-aws&logoColor=white)

## Architecture

```
Client → API Gateway → Lambda (FastAPI + Mangum) → DynamoDB
```

**AWS Services Used:**
- **AWS Lambda** — runs the FastAPI application
- **API Gateway** — HTTP routing and public endpoint
- **DynamoDB** — stores URL mappings (PAY_PER_REQUEST, free-tier eligible)
- **AWS SAM** — infrastructure as code (template.yaml)

## API

| Method | Path | Description |
|--------|------|-------------|
| POST | `/shorten` | Create a short URL |
| GET | `/{short_id}` | Redirect to original URL |
| GET | `/health` | Health check |

### Example

```bash
# Shorten a URL
curl -X POST https://<your-api-id>.execute-api.us-east-1.amazonaws.com/Prod/shorten \
  -H "Content-Type: application/json" \
  -d '{"url": "https://example.com/very/long/path"}'

# Response
{
  "short_id": "aB3xKz",
  "short_url": "https://<your-api-id>.execute-api.us-east-1.amazonaws.com/Prod/aB3xKz",
  "original_url": "https://example.com/very/long/path"
}
```

## Prerequisites

- AWS account (free tier works)
- [AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html) configured (`aws configure`)
- [SAM CLI](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/install-sam-cli.html)
- Python 3.11+

## Deploy to AWS

```bash
sam build
sam deploy --guided
```

On first deploy, SAM will prompt you for a stack name and region. After that, it saves your config to `samconfig.toml` for subsequent deploys.

## Run Locally

```bash
# With Docker
docker build -t url-shortener .
docker run -p 8000:8000 -e TABLE_NAME=urls -e AWS_REGION=us-east-1 url-shortener

# Or with SAM (emulates Lambda + API Gateway locally)
sam build && sam local start-api

# Or directly with uvicorn
pip install -r requirements.txt
uvicorn app.main:app --reload
```

## Tear Down

```bash
sam delete
```

## My Role

Solo build — FastAPI app, DynamoDB schema, SAM template, Dockerfile, and deploy flow.

## License

MIT

