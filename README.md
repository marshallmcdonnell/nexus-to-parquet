# Nexus to Parquet Converter

A Python package to convert Nexus HDF5 files (used in neutron scattering) to Parquet format.

## Installation

```bash
pip install -e .
```

## Usage

### Command Line

```bash
nexus-to-parquet input.nxs.h5 output.parquet
```

### Python API

```python
from nexus_to_parquet.converter import convert_nexus_to_parquet

convert_nexus_to_parquet('input.nxs.h5', 'output.parquet')
```

## What it does

Currently, extracts the detector event data from `entry/bank1_events` and saves `event_id` and `event_time_offset` to a Parquet file.

## Docker

### Building the Docker Image

```bash
docker build -t nexus-to-parquet .
```

### Running in Docker

Run the containerized CLI with volume mounts for the input and output files:

```bash
docker run -v /path/to/input.nxs.h5:/data/input.nxs.h5 \
           -v /path/to/output/:/data/output \
           nexus-to-parquet /data/input.nxs.h5 /data/output/output.parquet
```

Or using the current directory:

```bash
docker run -v "${PWD}"/REF_L_221474.nxs.h5:/data/input.nxs.h5 \
           -v "${PWD}"/output:/data/output \
           nexus-to-parquet /data/input.nxs.h5 /data/output/output.parquet
```

The Nexus file is volume-mounted as read-only input, and the output directory is where the converted Parquet file will be written.

## Testing

Run tests with:

```bash
pytest
```