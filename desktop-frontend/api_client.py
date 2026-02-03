import requests
from typing import Optional, Dict, Any

class APIClient:
    def __init__(self, base_url: str = "http://127.0.0.1:8000/api"):
        self.base_url = base_url
        self.token: Optional[str] = None
        
    def set_token(self, token: str):
        self.token = token
        
    def _headers(self) -> Dict[str, str]:
        headers = {"Content-Type": "application/json"}
        if self.token:
            headers["Authorization"] = f"Bearer {self.token}"
        return headers
    
    def login(self, username: str, password: str) -> Dict[str, Any]:
        response = requests.post(
            f"{self.base_url}/token/",
            json={"username": username, "password": password}
        )
        response.raise_for_status()
        return response.json()
    
    def get_dashboard(self) -> Dict[str, Any]:
        response = requests.get(
            f"{self.base_url}/dashboard/",
            headers=self._headers()
        )
        response.raise_for_status()
        return response.json()
    
    def get_equipment_stats(self) -> list:
        response = requests.get(
            f"{self.base_url}/equipment-stats/",
            headers=self._headers()
        )
        response.raise_for_status()
        return response.json()
    
    def get_uploads(self, page: int = 1) -> Dict[str, Any]:
        response = requests.get(
            f"{self.base_url}/uploads/?page={page}",
            headers=self._headers()
        )
        response.raise_for_status()
        return response.json()
    
    def upload_csv(self, file_path: str, filename: str) -> Dict[str, Any]:
        headers = {}
        if self.token:
            headers["Authorization"] = f"Bearer {self.token}"
            
        with open(file_path, 'rb') as f:
            files = {'file': (filename, f, 'text/csv')}
            data = {'filename': filename}
            response = requests.post(
                f"{self.base_url}/uploads/",
                headers=headers,
                files=files,
                data=data
            )
        response.raise_for_status()
        return response.json()
    
    def delete_upload(self, upload_id: int):
        response = requests.delete(
            f"{self.base_url}/uploads/{upload_id}/",
            headers=self._headers()
        )
        response.raise_for_status()
    
    def get_preview(self, upload_id: int) -> Dict[str, Any]:
        response = requests.get(
            f"{self.base_url}/uploads/{upload_id}/preview/",
            headers=self._headers()
        )
        response.raise_for_status()
        return response.json()