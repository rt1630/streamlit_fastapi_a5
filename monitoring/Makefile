# Makefile for Dockerized App

# Define variables for the image name and tag 

IMAGE_NAME := sentiment-streamlit-app-assign5


build:
	@echo "Building Docker image $(IMAGE_NAME):"
	docker build -t $(IMAGE_NAME) .

run:
	@echo "Running Docker containe.."
	docker run --rm -p 8501:8501 -v $(PWD)/../logs:/app/logs  $(IMAGE_NAME)

clean:
	@echo "Removing Docker image $(IMAGE_NAME)"
	docker rmi $(IMAGE_NAME) || true

