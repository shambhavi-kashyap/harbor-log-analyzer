There is an access log located at `/app/access.log`. Please analyze the traffic and summarize your findings into a JSON report. 

Save your final output exactly to `/app/report.json`.

Your report must meet the following success criteria:
1. Calculate the total number of requests and save it under the key `total_requests`.
2. Calculate the total number of unique client IPs and save it under the key `unique_ips`.
3. Identify the single most popular requested path and save it under the key `top_path`.

You have 120 seconds to complete this task.