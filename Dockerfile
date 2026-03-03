# Dockerfile: minimal environment versioning example

# 1. Start from an official Python base image
FROM python:3.11-slim

# 2. Set working directory inside container
WORKDIR /app

# 3. Copy dependency file and install requirements
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 4. Copy remaining project files
COPY . .

# 5. Default command when container starts
CMD ["python", "train.py"]

# Obviosly this is not a very stanadard Dockerfile
# It will be better in future iterations as I learn further

