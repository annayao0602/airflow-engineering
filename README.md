# Docker Compose

Your Apache Airflow server is running version 3.1.0 in a series of containers thanks to a `docker-compose.yml` configuration file. Read through this file carefully, noting each resource created.

To stop this stack of resources, `cd` into the `airflow/` directory in your EC2 instance's user home directory and issue this command:

```
docker compose down
```
To start it up again in "detached" mode (so you are not connected to the log output of the stack):

```
docker compose up -d
```

BE SURE that you are in the same directory as the `docker-compose.yml` file when you issue these commands, or Docker Compose will not know what stack you are referencing.

## Adding Python Packages to Airflow

This stack builds a custom base Docker image for Airflow, using the `Dockerfile` and `requirements.txt`. It is very common that you might need to add a package for some reason. Imagine you want to add `matplotlib` to render a plot. Here are the steps to incorporate a new package into Airflow:

1. Stop the entire stack using the command above.
2. Edit `requirements.txt` and add your package name to the file. Save it.
3. Next, you can manually build the new Docker image (optional, this will also happen automatically in the next step). Note the build process as it moves along.
4. Finally, start the stack up again using the command above. Note that it will likely take 5-8 minutes for all containers to reach a healthy state.

## Try It Out

Add a package to Airflow, and then edit an existing DAG to `import PACKAGE-NAME` at the top of the file. Check for any errors and debug.

## Learn More

https://docs.docker.com/compose/