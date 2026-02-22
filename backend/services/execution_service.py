import docker
import os

class ExecutionService:
    def __init__(self):
        self.client = docker.from_env()

    def run_python_code(self, code: str):
        # In a real production system, you would use a dedicated restricted network
        # and strict resource limits.
        try:
            container = self.client.containers.run(
                image="python:3.9-slim",
                command=["python", "-c", code],
                detach=False,
                mem_limit="128m",
                network_disabled=True,
                remove=True
            )
            return container.decode("utf-8")
        except Exception as e:
            return f"Error executing code: {str(e)}"

execution_service = ExecutionService()
