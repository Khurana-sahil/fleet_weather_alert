# Fleet Weather Alert (Django)

## Setup Instructions

1. Clone or unzip this project.
2. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Run migrations:
   ```bash
   python manage.py migrate
   ```
5. Start the server:
   ```bash
   python manage.py runserver
   ```
6. Use API endpoints:
   - List trucks: GET /api/trucks/
   - Add truck: POST /api/trucks/
   - Add weather event: POST /api/weather/
   - Generate alerts: POST /api/weather/generate_alerts/
   - View alerts: GET /api/alerts/
   - Acknowledge alert: POST /api/alerts/{id}/acknowledge/

### Optional
Use Django Admin to view data at /admin.
