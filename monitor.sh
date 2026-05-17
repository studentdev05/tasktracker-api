#!/bin/bash

# Адреса health endpoint TaskTracker API
URL="http://localhost:5000/health"

# Файл для запису історії перевірок
LOG_FILE="/opt/tasktracker-api/monitor.log"

# Файл стану з кількістю помилок поспіль
STATE_FILE="/opt/tasktracker-api/.monitor_state"

# Часова мітка для логу
TIMESTAMP=$(date '+%Y-%m-%d %H:%M:%S')

# Початкове значення лічильника помилок
if [ ! -f "$STATE_FILE" ]; then
    echo "0" > "$STATE_FILE"
fi

# Зчитування кількості попередніх невдалих перевірок
FAILURES=$(cat "$STATE_FILE")

# Отримання HTTP коду відповіді
HTTP_CODE=$(curl -s -o /dev/null -w "%{http_code}" "$URL")

# Обробка результату healthcheck
if [ "$HTTP_CODE" = "200" ]; then
    echo "[$TIMESTAMP] INFO: TaskTracker API is healthy (HTTP 200)" >> "$LOG_FILE"
    echo "0" > "$STATE_FILE"
else
    echo "[$TIMESTAMP] ERROR: TaskTracker API returned HTTP $HTTP_CODE" >> "$LOG_FILE"
    FAILURES=$((FAILURES + 1))
    echo "$FAILURES" > "$STATE_FILE"

    if [ "$FAILURES" -ge 3 ]; then
        echo "[$TIMESTAMP] [ALERT] TaskTracker API failed $FAILURES times in a row" >> "$LOG_FILE"
    fi
fi
