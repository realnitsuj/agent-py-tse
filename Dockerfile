# Use base image python:3-slim (based on debian)
FROM python:3-slim

# Add workdir
WORKDIR /app

# Copy the source code
COPY . .

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Expose the port
EXPOSE 8080

# Add the entrypoint
ENTRYPOINT ["python", "src/main.py"]