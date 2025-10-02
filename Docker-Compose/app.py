import time

import redis   ## Redis helps us in caching information and it will be caching within the memory itself i.e. in-memory cache.
## here basically the count will be saved with the redis
## redis is present as a image in the docker hub
from flask import Flask

app = Flask(__name__)
cache = redis.Redis(host='redis',port=6379)

def get_hit_count():
    retries = 5
    while True:
        try:
            return cache.incr('hits')
        except redis.exceptions.ConnectionError as exc:
            if retries == 0:
                raise exc
            retries -= 1
            time.sleep(0.5)

@app.route('/')
def hello():
    count = get_hit_count()
    return 'Hello Shubham! I have been seen {} times.\n'.format(count)

## WORKDIR me code folder(we are creating) where every file from this directory will be copied
## We are also specifying environment variables where we have specified our Flask app and the host where it will run(basically the ip where it will run).
## Copy command will copy all the files from the local repository(ur current repository) to the folder which u have created in ur work directory.
## i.e. in the dockerfile u have created a code folder in ur Work Dir. All the files in ur current repo will be copied in the code folder
## which u have created inside this docker image.
## EXPOSE command to specify the port number that will be specifically exposed from the container , for eg. if i write 5000 , i.e.
## inside the container this 5000 port will be exposed to the host environment.
## CMD ["flask","run"]  ---> This command will look for environment variables and then will start running it from there.


## docker-compose.yml ---> why is it used ?? So that we can run multiple containers and it will also be able to interact with each other.
## in docker-compose.yml when we write web(in services) it will specifically create a web service , this web service is going to use
## the docker file of the specific application.
## specifying build as . --> build will happen from the same root folder(current directory)


## Running the docker-compose:
## docker images ---> to check if any image is present or not
## docker compose up -----> Then automatically this docker-compose.yml file will get executed.
## docker compose stop ----> to stop the docker from running
## docker images ---> to get the id of existing images
## remove the images:
## docker image rm -f "image_id"  ---> remove the existing images
## docker compose up
## after u execute the above, host port (localhost) 8000 pe jaake u can see ur application running , as u have exposed it to 8000.
## if u run it for the first time the count will show 1 , if u start reloading it multiple times the count will increase, this is happening through the redis cache.


## Issue:
## If u bring changes in the code file like ur example if u change the name , and then reload it , the changes will not happen in the application.
## To make the changes occur u have to reload and do the entire process again.
## This issue can be fixed by docker volumes.
## Running different images as a container by using docker compose.
## docker images --> u will be able to see docker images : web-app and redis (mysql also if included read documentation , for mysql we need to set environmet variables)
## docker ps --> both the images web-app and redis are running and both are communicating with each other. In ports it will be showing that web-app is exposed from 8000 to 50.
## for redis image the port will automatically be assigned from the docker hub itself.
## docker compose stop ---> everything will be stopped
## Images will still be there.