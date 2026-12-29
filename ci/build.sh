#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
for app in applications/java-*; do
  mvn -B -ntp -f "$app/pom.xml" verify
  docker build -t "${app##*/}:1.0.0" "$app"
done
