from locust import HttpUser, task, between

class ApiUser(HttpUser):
    wait_time = between(0.5, 2)

    @task(4)
    def health(self):
        self.client.get("/health")

    @task(1)
    def invalid_login(self):
        self.client.post(
            "/api/login",
            json={"email": "loadtest@example.com", "password": "wrong"}
        )
