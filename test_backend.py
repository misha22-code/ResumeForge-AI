import requests
import os

BASE_URL = "http://127.0.0.1:8000"

def test_upload():
    # Test upload with a dummy file or check if endpoint exists
    # Since we don't have a file, just check if endpoint responds (will fail but confirm backend is up)
    try:
        response = requests.post(f"{BASE_URL}/upload")
        print(f"Upload endpoint status: {response.status_code}")
        if response.status_code == 422:  
            print("Backend is responding for /upload")
        else:
            print(f"Unexpected response: {response.text}")
    except Exception as e:
        print(f"Error testing /upload: {e}")

def test_ask():
    data = {"question": "What is your experience?"}
    try:
        response = requests.post(f"{BASE_URL}/ask", json=data)
        print(f"Ask endpoint status: {response.status_code}")
        if response.status_code == 200:
            result = response.json()
            print(f"Response: {result}")
        else:
            print(f"Error: {response.text}")
    except Exception as e:
        print(f"Error testing /ask: {e}")

def test_ats_score():
    data = {"job_role": "ML Engineer"}
    try:
        response = requests.post(f"{BASE_URL}/ats-score", json=data)
        print(f"ATS Score endpoint status: {response.status_code}")
        if response.status_code == 200:
            result = response.json()
            print(f"Response: {result}")
        else:
            print(f"Error: {response.text}")
    except Exception as e:
        print(f"Error testing /ats-score: {e}")

def test_interview_qa():
    data = {"job_role": "ML Engineer"}
    try:
        response = requests.post(f"{BASE_URL}/interview-qa", json=data)
        print(f"Interview QA endpoint status: {response.status_code}")
        if response.status_code == 200:
            result = response.json()
            print(f"Response: {result}")
        else:
            print(f"Error: {response.text}")
    except Exception as e:
        print(f"Error testing /interview-qa: {e}")

if __name__ == "__main__":
    print("Testing backend APIs...")
    test_upload()
    test_ask()
    test_ats_score()
    test_interview_qa()
    print("Testing complete.")
