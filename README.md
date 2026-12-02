# Week 07 — Performance & Elasticity
Client → Kubernetes Service → Flask replicas (2–6) → shared Redis (TTL 60s). HPA reads CPU metrics and changes replica count. Cache misses simulate a 500ms query; hits return shared cached data. A separate uncached CPU-heavy route drives HPA.

## Run on Colima K3s
```sh
colima start
kubectl config current-context
kubectl get nodes
kubectl top nodes
docker build -t week07-cache:local .
docker save week07-cache:local -o /tmp/week07-cache.tar
colima ssh -- sudo k3s ctr images import /tmp/week07-cache.tar
kubectl apply -f k8s.yaml
kubectl rollout status deployment/cache-app
kubectl port-forward svc/cache-app 8081:8080
```
K3s normally includes metrics-server. If `kubectl top nodes` fails, inspect `kubectl -n kube-system get pods` and resolve metrics before proceeding. If image import cannot see the host /tmp path, save the tar inside your home directory (shared with Colima) and import that absolute path instead.

In another terminal:
```sh
curl -i -w '\nTotal: %{time_total}s\n' http://localhost:8081/api/data/demo
curl -i -w '\nTotal: %{time_total}s\n' http://localhost:8081/api/data/demo
kubectl exec deploy/redis -- redis-cli TTL data:demo
kubectl get hpa -w
```
In a third terminal, from this directory:
```sh
kubectl apply -f load.yaml
kubectl top pods
# After observing scale-up:
kubectl delete -f load.yaml
kubectl get hpa -w
```
Allow several minutes for metric sampling and the 60-second scale-down stabilization window. Browser: http://localhost:8081. Check Network headers and logs with `kubectl logs -l app=cache-app --tail=30`.

## AI disclosure
Tool: ChatGPT. User prompt: “now do this ?” with the attached Week 07 assignment specification (retain that specification with the prompt log). The generated implementation uses Redis rather than process-local storage, explicit EX=60, CPU requests and limits, and a scale-down stabilization window. These are design safeguards, not claims of actual defects manually fixed. Review the initial code and document any actual changes you make before recording.

## QA results (pending local execution)
- [ ] MISS latency and header: ___
- [ ] HIT latency and header: ___
- [ ] Redis TTL: ___
- [ ] Baseline 2 replicas and CPU metric available: ___
- [ ] Load triggers scale-up: peak CPU ___, replicas ___
- [ ] Load removed; returns to 2 replicas: ___
- [ ] Network 200 and clean logs: ___
