### Sample requests (curl)

Create applicant + application:
curl -X POST http://localhost:8000/api/applications/ \\
  -H 'Content-Type: application/json' \\
  -d '{"applicant": {"first_name":"John","last_name":"Doe","email":"john@example.com"}, "amount": 45000, "purpose":"Car"}'

List applications:
curl http://localhost:8000/api/applications/

