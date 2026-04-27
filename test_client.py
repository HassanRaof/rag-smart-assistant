"""
test_client.py - Test Client for RAG API
----------------------------------------
Usage:
    python test_client.py <pdf_file_path>

Example:
    python test_client.py test_document.pdf
"""

import requests
import sys
import json
from pathlib import Path

# API Configuration
BASE_URL = "http://127.0.0.1:8000"

def print_header(title):
    """Print a formatted header"""
    print("\n" + "="*60)
    print(f"📌 {title}")
    print("="*60)

def test_health():
    """Test if the server is running"""
    print_header("Server Health Check")
    try:
        response = requests.get(f"{BASE_URL}/health")
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Status: {data['status']}")
            print(f"🎯 Ready: {data['ready']}")
            print(f"📦 Version: {data['api_version']}")
            return True
        else:
            print(f"❌ Error: {response.status_code}")
            return False
    except requests.exceptions.ConnectionError:
        print("❌ Server is not running! Make sure to run: python main.py")
        return False

def upload_pdf(pdf_path):
    """Upload a PDF file to the server"""
    print_header("Uploading PDF File")
    
    if not Path(pdf_path).exists():
        print(f"❌ File not found: {pdf_path}")
        return False
    
    try:
        with open(pdf_path, 'rb') as f:
            files = {'file': f}
            response = requests.post(f"{BASE_URL}/upload", files=files)
            
            if response.status_code == 200:
                data = response.json()
                print(f"✅ {data['message']}")
                print(f"📄 Pages: {data['pages']}")
                print(f"✂️ Chunks: {data['chunks']}")
                return True
            else:
                print(f"❌ Error: {response.status_code}")
                print(f"📝 Details: {response.text}")
                return False
    except Exception as e:
        print(f"❌ Upload failed: {str(e)}")
        return False

def ask_question(question):
    """Send a question to the API"""
    try:
        response = requests.post(
            f"{BASE_URL}/ask",
            json={"question": question},
            headers={"Content-Type": "application/json"}
        )
        
        if response.status_code == 200:
            data = response.json()
            print(f"\n🤖 **Answer:**")
            print(f"   {data['answer']}")
            
            if data.get('sources'):
                print(f"\n📚 **Sources:** {', '.join(data['sources'])}")
            
            if data.get('pages'):
                print(f"📄 **Pages:** {', '.join(map(str, data['pages']))}")
            
            return True
        else:
            print(f"❌ Error: {response.status_code}")
            print(f"📝 Details: {response.text}")
            return False
    except Exception as e:
        print(f"❌ Question failed: {str(e)}")
        return False

def interactive_mode():
    """Interactive mode for asking multiple questions"""
    print_header("Interactive Mode")
    print("💡 Type 'exit' to quit, 'help' for assistance")
    
    while True:
        print("\n" + "-"*40)
        question = input("❓ Your question: ").strip()
        
        if question.lower() == 'exit':
            print("👋 Goodbye!")
            break
        elif question.lower() == 'help':
            print("📖 Ask any question about the uploaded document")
            print("Example: What is the main topic?")
            print("Example: Summarize the key points")
            continue
        elif not question:
            continue
        
        ask_question(question)

def main():
    """Main function"""
    print_header("🧠 RAG Smart Assistant - Test Client")
    
    # Check if server is running
    if not test_health():
        print("\n⚠️ Please start the server first:")
        print("   python main.py")
        sys.exit(1)
    
    # Get PDF file path
    if len(sys.argv) > 1:
        pdf_file = sys.argv[1]
    else:
        print("\n📁 No PDF file specified. Enter path now:")
        pdf_file = input("PDF path: ").strip()
    
    # Upload the file
    if not upload_pdf(pdf_file):
        print("\n⚠️ Failed to upload file. Please check:")
        print("   1. File exists")
        print("   2. File is a valid PDF")
        print("   3. Server is running")
        sys.exit(1)
    
    # Start interactive mode
    interactive_mode()

if __name__ == "__main__":
    main()