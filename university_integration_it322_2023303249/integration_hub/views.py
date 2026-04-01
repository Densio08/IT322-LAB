from rest_framework.views import APIView
from rest_framework.response import Response
import requests

class IntegratedStudentView(APIView):
    def get(self, request, student_id):
        # 1. Define the endpoints of our "Spokes"
        # Note: We assume the server is running on localhost:8000
        base_url = "http://127.0.0.1:8000/api"
        
        student_url = f"{base_url}/students/"
        library_url = f"{base_url}/library/"
        payment_url = f"{base_url}/payments/"

        # 2. Fetch data from the Student App
        # We need to filter by student_id to find the right person
        student_response = requests.get(student_url)
        student_data = next((item for item in student_response.json() if item["student_id"] == student_id), None)

        if not student_data:
            return Response({"error": "Student not found"}, status=404)

        # 3. Fetch data from Library App (Simulating a check for fines)
        library_response = requests.get(library_url)
        library_record = next((item for item in library_response.json() if item["student_id"] == student_id), None)

        # 4. Fetch data from Payment App (Simulating tuition check)
        payment_response = requests.get(payment_url)
        payment_record = next((item for item in payment_response.json() if item["student_id"] == student_id), None)

        # 5. Data Transformation (The "Integration" Step)
        # Consolidate everything into one Unified Profile
        unified_data = {
            "profile": {
                "full_name": student_data.get("name"),
                "course": student_data.get("course"),
                "email": student_data.get("email")
            },
            "financial_status": {
                "library_fines": library_record.get("amount_due") if library_record and library_record.get("has_fines") else "0.00",
                "tuition_paid": payment_record.get("amount_paid") if payment_record else "0.00",
                "last_payment_date": payment_record.get("date_paid") if payment_record else "N/A"
            },
            "system_status": "Integrated"
        }

        return Response(unified_data)