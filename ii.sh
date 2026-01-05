#!/bin/bash

# ============================================
# Sentience Hub Structural Audit Script
# File: ii.sh
# ============================================

ROOT_DIR="$HOME/sentience_hub"
DESKTOP="$HOME/Desktop"
TIMESTAMP=$(date +"%Y-%m-%d_%H-%M-%S")
REPORT="$DESKTOP/sentience_hub_audit_$TIMESTAMP.txt"

echo "Sentience Hub Audit Report" > "$REPORT"
echo "Timestamp: $TIMESTAMP" >> "$REPORT"
echo "Root directory: $ROOT_DIR" >> "$REPORT"
echo "----------------------------------------" >> "$REPORT"
echo "" >> "$REPORT"

if [ ! -d "$ROOT_DIR" ]; then
    echo "[ERROR] sentience_hub directory not found at $ROOT_DIR" >> "$REPORT"
    exit 1
fi

# Walk through directories
find "$ROOT_DIR" -type d | while read -r dir; do
    echo "Directory: ${dir#$ROOT_DIR/}" >> "$REPORT"
    echo "----------------------------------------" >> "$REPORT"

    files_found=false

    # Inspect files in directory
    for file in "$dir"/*; do
        if [ -f "$file" ]; then
            files_found=true
            filename=$(basename "$file")
            extension="${filename##*.}"

            echo "File: $filename" >> "$REPORT"

            # Check file size
            if [ ! -s "$file" ]; then
                echo "  [FAIL] File is empty" >> "$REPORT"
                continue
            else
                echo "  [OK] Non-empty" >> "$REPORT"
            fi

            # Extension check
            case "$extension" in
                py|sh|txt)
                    echo "  [OK] Extension .$extension" >> "$REPORT"
                    ;;
                *)
                    echo "  [WARN] Unexpected extension .$extension" >> "$REPORT"
                    ;;
            esac

            # Relevance check: look for module docstring or header comment
            if grep -qE '"""|^#' "$file"; then
                echo "  [OK] Contains header / docstring" >> "$REPORT"
            else
                echo "  [WARN] No clear header or docstring found" >> "$REPORT"
            fi

            echo "" >> "$REPORT"
        fi
    done

    if [ "$files_found" = false ]; then
        echo "  [INFO] No files in this directory" >> "$REPORT"
        echo "" >> "$REPORT"
    fi

    echo "" >> "$REPORT"
done

echo "========================================" >> "$REPORT"
echo "Audit complete." >> "$REPORT"
echo "Report written to: $REPORT" >> "$REPORT"
