# Flask + MongoDB Kubernetes Deployment (with Autoscaling)

This project demonstrates a complete deployment of a containerized Flask application with MongoDB on Kubernetes using:

- Docker
- Minikube (Docker driver)
- Kubernetes Deployments, StatefulSets, PV/PVC
- Horizontal Pod Autoscaler (HPA)
- Metrics Server

It satisfies the assignment requirements provided by FarAlpha Technologies, including:
- Containerizing a Flask API
- MongoDB persistent backend
- Kubernetes deployment
- Autoscaling with HPA
- Capturing logs & screenshots of scaling events

---

## 📁 Project Structure

flask-mongo-app/
│── app.py
│── requirements.txt
│── Dockerfile
│── README.md
└── k8s/
├── mongo-pv.yaml
├── mongo-pvc.yaml
├── mongo-statefulset.yaml
├── mongo-service.yaml
├── flask-deployment.yaml
├── flask-service.yaml
└── flask-hpa.yaml

-----------------------------

# 1. Flask Application

### **Endpoints**
### 3. Kubernetes Deployment ###

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Returns welcome message + timestamp |
| POST | `/data` | Inserts JSON into MongoDB |
| GET | `/data` | Retrieves all records |

---

# 2. Docker

### **Build the image**
```bash
docker build -t vivekgupta1215/flask-mongo-app:latest .
### Push to Docker Hub ###
```bash
docker push vivekgupta1215/flask-mongo-app:latest
```

# 3. Kubernetes Deployment ###
  3.1 Start Minikube
  ```bash
  minikube start

  #Enable metrics server:
  ```bash
  minikube addons enable metrics-server

  3.2 Apply MongoDB manifests
  ```bash
  kubectl apply -f k8s/mongo-pv.yaml
  kubectl apply -f k8s/mongo-pvc.yaml
  kubectl apply -f k8s/mongo-statefulset.yaml
  kubectl apply -f k8s/mongo-service.yaml
  
  ##Check MongoDB Pod:
  ```bash
  kubectl get pods
  ```
  3.3 Deploy Flask App
  ```bash
  kubectl apply -f k8s/flask-deployment.yaml
  kubectl apply -f k8s/flask-service.yaml

  Check pods:
  kubectl get pods -l app=flask-app
  ```

# 4. Accessing the Application
Because Minikube is running with the Docker driver on Windows, NodePort is not directly accessible.

Use port-forwarding: 
```bash
 kubectl port-forward svc/flask-service 8080:5000

 Now test:
 #GET /
 curl http://127.0.0.1:8080/

 #POST /data
 curl -X POST -H "Content-Type: application/json" -d "{\"name\":\"vivek\",\"task\":\"assignment\"}" http://127.0.0.1:8080/data

 #GET /data
 curl http://127.0.0.1:8080/data
```

# 5. Autoscaling (HPA)
 Apply the autoscaler:
 ```bash 
 Apply the autoscaler:
 ```
# Generate Load (CPU boost)
In separate terminals:
 ```bash
 #Window 1 (watch HPA):
 kubectl get hpa -w

 #Window 2 (watch pods):
 kubectl get pods -w

 #Window 3 (generate load):
 cmd
 for /l %i in (1,0,2) do curl http://127.0.0.1:8080/
 ```

# Autoscaling Screenshots 
 Screenshot 1 – HPA Scaling Output
 (showing replicas increase from 2 → 3)
 ![alt text](image.png)

 Screenshot 2 – Pods Created by Autoscaler
 (showing additional flask-app pods like flask-app-xxxx)
 ![alt text](image-1.png)
 

 