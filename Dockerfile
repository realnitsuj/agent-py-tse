FROM python:3-slim

# Copy the source code
COPY . .

# Install dependencies
RUN pip install --no-cache-dir pylint coverage -r requirements.txt

# Expose the port
EXPOSE 8080

# Add the entrypoint
ENTRYPOINT ["python", "src/main.py"]