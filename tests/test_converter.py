import pytest
import os
import pandas as pd
import pyarrow.parquet as pq
from nexus_to_parquet.converter import convert_nexus_to_parquet

def test_convert_nexus_to_parquet():
    input_file = 'REF_L_221474.nxs.h5'
    output_file = 'test_output.parquet'
    
    # Ensure output file doesn't exist
    if os.path.exists(output_file):
        os.remove(output_file)
    
    # Call the function
    convert_nexus_to_parquet(input_file, output_file)
    
    # Check if output file exists
    assert os.path.exists(output_file)
    
    # Read the parquet file and check it has data
    table = pq.read_table(output_file)
    df = table.to_pandas()
    assert not df.empty
    assert 'event_id' in df.columns
    assert 'event_time_offset' in df.columns
    
    # Clean up
    os.remove(output_file)