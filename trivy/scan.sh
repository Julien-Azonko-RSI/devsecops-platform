#!/bin/bash

echo "========================================="
echo "   SCAN DE VULNERABILITES TRIVY"
echo "========================================="

IMAGES=(
  "devsecops-platform-flask"
  "nginx:alpine"
  "postgres:16"
  "redis:7"
)

for IMAGE in "${IMAGES[@]}"
do
  echo ""
  echo ">>> Scan de : $IMAGE"
  echo "-----------------------------------------"
  trivy image --severity HIGH,CRITICAL "$IMAGE"
done

echo ""
echo "========================================="
echo "   SCAN TERMINE"
echo "========================================="
