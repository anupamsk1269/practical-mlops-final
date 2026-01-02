from locust import HttpUser, task, between

class MLOpsUser(HttpUser):
    host = "http://localhost:8080"  # <--- Add this line
    wait_time = between(1, 5)

    @task
    def load_test_endpoint(self):
        self.client.get("/")