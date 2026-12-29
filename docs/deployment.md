# Deployment

[← Back to README](../README.md)

```mermaid
flowchart LR
    P[Push to main] --> B[Build Docker image]
    B --> R[Push to AWS ECR]
    R --> S[SSH into EC2]
    S --> D[Pull image and<br/>restart container]
```

## Requirements

- An ECR repository
- An Ubuntu EC2 instance with Docker and the AWS CLI, allowed to pull from ECR
- A security group that opens port 8080 only to who needs it

## GitHub secrets

| Secret | Purpose |
|---|---|
| `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY` | Push images to ECR |
| `AWS_DEFAULT_REGION` | AWS region |
| `ECR_REGISTRY`, `ECR_REPO` | Image location |
| `EC2_HOST`, `EC2_USER`, `EC2_SSH_KEY` | SSH access to the server |
| `PINECONE_API_KEY`, `GOOGLE_API_KEY` | Passed to the container |

Use IAM permissions limited to what deployment needs.
