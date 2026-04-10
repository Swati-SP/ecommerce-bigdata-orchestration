import os
import time
from datetime import datetime

# Create log file if not exists
LOG_FILE = "pipeline_log.txt"

def log(message):
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(f"{datetime.now()} - {message}\n")

print("🚀 Starting Scheduled Pipeline...\n")

while True:
    try:
        log("🚀 Pipeline started")

        # ================= INGESTION =================
        print("📥 Running Ingestion...")
        if os.system("python scripts/ingestion.py") != 0:
            raise Exception("Ingestion failed")
        log("✅ Ingestion completed")

        # ================= CLEANING =================
        print("🧹 Running Cleaning...")
        if os.system("python scripts/cleaning.py") != 0:
            raise Exception("Cleaning failed")
        log("✅ Cleaning completed")

        # ================= TRANSFORMATION =================
        print("⚙️ Running Transformation...")
        if os.system("python scripts/transformation.py") != 0:
            raise Exception("Transformation failed")
        log("✅ Transformation completed")

        # ================= ANALYSIS =================
        print("📊 Running Analysis...")
        if os.system("python scripts/analysis.py") != 0:
            raise Exception("Analysis failed")
        log("✅ Analysis completed")

        log("🎉 Pipeline completed successfully\n")
        print("✅ Pipeline executed successfully!")

    except Exception as e:
        log(f"❌ Error: {str(e)}\n")
        print("❌ Error occurred:", e)

    # ⏰ Run every 30 seconds (faster for demo)
    print("⏳ Waiting for next run...\n")
    time.sleep(30)