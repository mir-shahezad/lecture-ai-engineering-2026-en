# Lecture 07 answers

## Exercise

<!-- Leave unfinished steps blank. Omit account IDs, emails, tokens, passwords and public app URLs. The STS ARN includes your email. Copy plan excerpts using the redacted command from STEP 3 item 5. -->

Paste the filtered plan from STEP 3 item 5.

- STEP 3 final plan line — `Plan: 36 to add, 0 to change, 0 to destroy.`
- STEP 3 block from `# aws_lambda_function.chat will be created` through the closing brace

```text
  # aws_lambda_function.chat will be created
  + resource "aws_lambda_function" "chat" {
      + architectures                  = (known after apply)
      + arn                            = (known after apply)
      + code_sha256                    = (known after apply)
      + filename                       = "./.build/chat_lambda.zip"
      + function_name                  = "simplechat-chat"
      + handler                        = "index.lambda_handler"
      + id                             = (known after apply)
      + invoke_arn                     = (known after apply)
      + last_modified                  = (known after apply)
      + memory_size                    = 128
      + package_type                   = "Zip"
      + publish                        = false
      + qualified_arn                  = (known after apply)
      + qualified_invoke_arn           = (known after apply)
      + region                         = "us-east-1"
      + reserved_concurrent_executions = -1
      + response_streaming_invoke_arn  = (known after apply)
      + role                           = (known after apply)
      + runtime                        = "python3.14"
      + signing_job_arn                = (known after apply)
      + signing_profile_version_arn    = (known after apply)
      + skip_destroy                   = false
      + source_code_hash               = "97za2F2JQ5p2DkQFhVZZKgsRebHPG5rElraaqnXIPoM="
      + source_code_size               = (known after apply)
      + tags_all                       = {
          + "Environment" = "Dev"
          + "ManagedBy"   = "Terraform"
          + "Project"     = "simplechat"
        }
      + timeout                        = 30
      + version                        = (known after apply)

      + environment {
          + variables = {
              + "MODEL_ID"                = "us.amazon.nova-lite-v1:0"
              + "SHARED_BEDROCK_ROLE_ARN" = "arn:aws:iam::<ACCOUNT_ID>:role/simplechat-shared-bedrock"
            }
        }

      + ephemeral_storage (known after apply)

      + logging_config (known after apply)

      + tracing_config (known after apply)
    }
```

- STEP 4 final apply line — `Apply complete! Resources: 36 added, 0 changed, 0 destroyed.`
- STEP 4 `cloudfront_distribution_id` — omitted here; retrieve locally with `terraform output -raw cloudfront_distribution_id` if required for submission.
- STEP 5 unauthenticated API result (first curl line) — `HTTP/2 401`
- STEP 5 Lambda logs (filtered using the command in the exercise)

```text
2026-12-06T19:50:02Z Using model: us.amazon.nova-lite-v1:0
2026-12-06T19:50:06Z Bedrock response: usage: inputTokens=6, outputTokens=40, totalTokens=46
2026-12-06T19:50:06Z REPORT Duration: 6076.87 ms, Billed Duration: 6430 ms, Memory Size: 128 MB, Max Memory Used: 92 MB, Init Duration: 352.51 ms
```

- Observations and questions — Signed in and received a chat answer; an unauthenticated API request returned 401. The log excerpt above omits log-stream and request IDs and response text. The deployed Lambda policy allows `bedrock:InvokeModel` and `bedrock:InvokeModelWithResponseStream` on `*`; this broad permission needs instructor review.

## Homework

<!-- Proceed in order and submit what you complete. -->

- Progress (Basic / Implementation / Advanced 1 / Advanced 2) — Basic completed.
- Work performed — Built the frontend, configured Terraform, reviewed and applied the saved plan, tested sign-in and chat, checked the unauthenticated API response, inspected logs and listed Terraform state.
- Basic results (operation, access, architecture and monthly estimate) —
  - The CloudFront URL serves the page publicly; the website S3 bucket blocks public access and CloudFront accesses it through origin access control. Cognito manages invited users; self-sign-up is disabled. `POST /chat` requires a Cognito token; unauthenticated access returned 401.
  - State resources map to CloudFront (`aws_cloudfront_distribution.website`), frontend S3 (`aws_s3_bucket.website` and `aws_s3_object.*`), Cognito (`aws_cognito_user_pool.chatbot`, `aws_cognito_user.allowed`), API Gateway (`aws_api_gateway_*`), Lambda (`aws_lambda_function.chat`), IAM (`aws_iam_role_policy.chat_lambda_bedrock`) and logs (`aws_cloudwatch_log_group.chat_lambda`). Lambda calls Bedrock Nova Lite. The separate state bucket was created by the setup script.
  - At 100 users × 10 questions × 20 days = 20,000 calls per month, assuming the observed 6 input and 40 output tokens each time, usage is 120,000 input and 800,000 output tokens. I checked the US East (N. Virginia) standard on-demand Nova Lite rates for US cross-region inference on [AWS Bedrock pricing](https://aws.amazon.com/bedrock/pricing/) on 2026-12-07: $0.06 per million input tokens and $0.24 per million output tokens. Inference is $0.0072 + $0.192 = **$0.1992/month**. This excludes other services and free-tier discounts; conversation history can increase input tokens.
- Where you used AI and what you verified yourself — AI guided the steps, reviewed the pasted outputs and drafted this write-up. I ran the commands, signed in, tested chat and the unauthenticated API, and inspected the plan, logs, state list and pricing.
- Observations and questions — The single observed request used 6 input and 40 output tokens. Lambda duration was 6076.87 ms, with a 352.51 ms initialization duration. One request is not a representative average.

### Implementation

- Change and reason
- Plan differences (final line and changed resources)
- Before/after results for the same question
- Rollback procedure and result

### Advanced 1

- Provider and model
- API details (authentication and request/response format)
- How the API key was provided (omit the key)
- Observed failure and evidence for its cause and fix
- Results (for example Lambda logs)
- Restoration before Advanced 2 (final plan line and `Using model:`)

### Advanced 2

<!-- Redact IDs and emails. Use the redacted STEP 3 command for plan excerpts. -->

- 2-1 criteria set before Green
- 2-1 Green change
- 2-1 final plan lines for alias, canary, switch and rollback
- 2-1 canary counts by version and observed differences
- 2-1 switch or rollback decision and reason
- 2-1 rollback time
- 2-1 drift after changing the alias outside Terraform and how you reconciled it
- 2-2 AI used and prompt
- 2-2 deployment report and decision
- 2-2 canary report and decision
- 2-2 switch report and decision
- 2-2 AI mistakes or rule violations and differences from 2-1

## Cleanup

<!-- Complete and push when done with AWS. If continuing beyond the deadline, record the planned cleanup date and update this section afterward. -->

- Cleanup status — Terraform destroy and state bucket deletion completed on 2026-12-07. I checked the listed services in the AWS console and found no remaining Simplechat resources.
- Final `terraform destroy` line — `Destroy complete! Resources: 36 destroyed.`
- Final state bucket deletion line (redact the account ID) — `Deleted bucket simplechat-tfstate-<ACCOUNT_ID>-us-east-1.`
