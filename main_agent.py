import os
import json

class CloudOpsAgent:
    def __init__(self, knowledge_path="./cac-dich-vu-aws-khac"):
        self.knowledge_base = knowledge_path
        self.supported_services = ["glue", "athena", "step-functions", "lambda"]

    def scan_infrastructure(self):
        print(f"[*] Scanning local knowledge base at: {self.knowledge_base}")
        # Giả lập việc quét các thư mục demo trong ảnh của bạn
        modules = [d for d in os.listdir(self.knowledge_base) if os.path.isdir(os.path.join(self.knowledge_base, d))]
        return modules

    def generate_iac_plan(self, prompt):
        print(f"[>] Reasoning for prompt: '{prompt}'")
        # Logic giả lập: Nếu nhắc đến 'ETL' thì ưu tiên Glue
        if "ETL" in prompt.upper():
            return "Plan: Deploy AWS Glue Job + S3 Trigger via Terraform"
        return "Plan: Standard Serverless Stack (Lambda + API Gateway)"

if __name__ == "__main__":
    agent = CloudOpsAgent()
    print("--- CloudOps-Agent Initialized ---")
    found_modules = agent.scan_infrastructure()
    print(f"[!] Found {len(found_modules)} reference modules.")
    print(agent.generate_iac_plan("Build a serverless ETL for S3 logs"))