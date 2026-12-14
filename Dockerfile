FROM python:3.11-slim

ENV PYTHONUNBUFFERED=1

WORKDIR /app

# Install build dependencies and runtime packages
COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

# Copy the project
COPY . .

# Set production environment
ENV FLASK_ENV=production
ENV PYTHONPATH=/app/backEnd

EXPOSE 5000

# Run with Waitress WSGI server
CMD ["python", "-m", "waitress", "--listen=*:5000", "backEnd.app1:app"]
