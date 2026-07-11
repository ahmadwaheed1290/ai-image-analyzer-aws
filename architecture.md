# Architecture

## Request Flow

```
User uploads image
       |
       v
CloudFront CDN (HTTPS)
       |
       v
API Gateway — POST /analyze
       |
       v
AWS Lambda (Python 3.12)
       |
       v
Amazon Rekognition
       |
       v
Labels + Confidence Scores
       |
       v
Response to Frontend
```

## AWS Services Used

| Service | Purpose |
|---------|---------|
| AWS Lambda | Serverless function to process requests |
| Amazon Rekognition | AI image analysis |
| API Gateway | REST API endpoint |
| Amazon S3 | Frontend hosting |
| CloudFront | Global CDN delivery |
| IAM | Permissions management |

## Cost

Near-zero monthly cost — Lambda runs only when requests come in.
Free tier covers 5,000 image analyses per month.
