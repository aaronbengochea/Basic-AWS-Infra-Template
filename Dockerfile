FROM python:3.12-slim

# Install dependencies
RUN pip install flask boto3

# Copy app
COPY ecs_app /app
WORKDIR /app

# Expose port 8080
EXPOSE 8080

# Command
CMD ["python", "app.py"]
