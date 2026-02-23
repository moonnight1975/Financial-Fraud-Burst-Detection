# Metrics calculation
# core/performance.py

def calculate_metrics(blocks, schedule_result, start_time, end_time):
    return {
        "blocks_scanned": len(schedule_result["access_order"]),
        "seek_distance": schedule_result["seek_distance"],
        "execution_time": end_time - start_time
    }