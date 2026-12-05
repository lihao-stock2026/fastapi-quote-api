#!/bin/bash
# 一条命令启动：bash run.sh
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
