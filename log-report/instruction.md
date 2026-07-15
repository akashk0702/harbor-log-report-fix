An Apache-style access log is available at /app/access.log.

Analyze the log and generate a JSON report at /app/report.json.

Your report must satisfy all of the following:

1. The value of `total_requests` must equal the total number of requests in the log.
2. The value of `unique_ips` must equal the number of unique client IP addresses in the log.
3. The value of `top_path` must equal the most frequently requested request path.
4. The output must be valid JSON written to `/app/report.json` and contain exactly these keys:
   - total_requests
   - unique_ips
   - top_path

You have 120 seconds to complete this task.