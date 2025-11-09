# Start with an official Python base image
FROM python:3.9-slim

# Set the working directory inside the container
WORKDIR /app

# Copy the requirements file into the container
COPY ./app/requirements.txt .

# Install the dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy the entire Streamlit app folder
COPY ./app /app

#make the volume directory
RUN mkdir -p /app/logs

# Expose the port Streamlit runs on
EXPOSE 8501

# Command to run the Streamlit application
# --server.enableCORS=false is added to allow cross-origin requests from the browser
CMD ["streamlit", "run", "main.py", "--server.enableCORS=false"]
