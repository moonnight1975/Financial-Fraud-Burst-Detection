# Disk block simulation
# core/disk_engine.py

def create_disk_blocks(df, block_size):
    """
    Divides dataframe into disk blocks.
    Returns list of blocks.
    """
    blocks = []
    
    for i in range(0, len(df), block_size):
        block = df.iloc[i:i + block_size]
        blocks.append(block)
    
    return blocks