# use an artificial lightweight python image as a parent image
FROM python:3.9-slim

# set the working directory in the container to /app 
WORKDIR /app

# copy the requirement file into the container /app
COPY ./app/requirements.txt . 

# install only needed packages specified in requirements.txt 
RUN pip install --no-cache-dir -r requirements.txt

# copy the rest of the applications code into the container at /app
COPY ./app /app


# make port 8501 available to the world outside this container 
EXPOSE 8000

# make the volume directory
RUN mkdir -p /app/logs

# define the command to run your app when the container starts 
CMD ["uvicorn", "main:app", "--host" , "0.0.0.0", "--port",  "8000", "--reload"]

