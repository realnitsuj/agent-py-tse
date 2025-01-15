# agent-py

## Requirements
### Option 1: Local Setup
---
- Python 3.1X.X

### Option 2: Docker Setup  
---
- Docker

## Run project
### Running Locally 
---
* Clone the repo, including the example data:
```
git clone https://devops.telecomste.fr/printerfaceadmin/2024-25/group4/agent
```
* Create a new virtual environment:
```
make environment
```
* Run environment:
```
make debug
#or
make run
```

### Running With Docker
---
```
docker run -p 8080:8080 devops.telecomste.fr:5050/printerfaceadmin/2024-25/group4/agent:latest
```