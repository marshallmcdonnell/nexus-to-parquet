import h5py
import pandas as pd
import pyarrow as pa
import pyarrow.parquet as pq

def convert_nexus_to_parquet(input_file, output_file):
    with h5py.File(input_file, 'r') as f:
        # Extract event data from bank1_events
        event_id = f['entry/bank1_events/event_id'][:]
        event_time_offset = f['entry/bank1_events/event_time_offset'][:]
        event_index = f['entry/bank1_events/event_index'][:]
        
        # For simplicity, create a DataFrame with event_id and time_offset
        # Note: event_index is per pulse, so we might need to expand
        # But for basic test, just use the arrays directly if same length
        if len(event_id) == len(event_time_offset):
            df = pd.DataFrame({
                'event_id': event_id,
                'event_time_offset': event_time_offset
            })
        else:
            # If lengths differ, perhaps only use the main arrays
            df = pd.DataFrame({
                'event_id': event_id,
                'event_time_offset': event_time_offset[:len(event_id)]
            })
        
        # Convert to Arrow table and write to Parquet
        table = pa.Table.from_pandas(df)
        pq.write_table(table, output_file)