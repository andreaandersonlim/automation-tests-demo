import pytest
import requests
import os
from dotenv import load_dotenv

load_dotenv()

@pytest.fixture
def client():
    host = os.getenv('HOST', 'http://localhost:8000')
    
    class Client:
        def post(self, endpoint, data):
            return requests.post(f"{host}{endpoint}", json=data)
        
        def get(self, endpoint):
            return requests.get(f"{host}{endpoint}")

    return Client()
