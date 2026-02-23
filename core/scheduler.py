# FCFS scheduling logic
# core/scheduler.py

def fcfs_schedule(blocks):
    """
    First Come First Serve scheduling.
    Access blocks sequentially.
    """
    accessed_blocks = []
    seek_distance = 0
    current_position = 0

    for i in range(len(blocks)):
        accessed_blocks.append(i)
        seek_distance += abs(i - current_position)
        current_position = i

    return {
        "access_order": accessed_blocks,
        "seek_distance": seek_distance
    }