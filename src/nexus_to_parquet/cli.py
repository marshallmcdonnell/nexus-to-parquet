import click
from .converter import convert_nexus_to_parquet

@click.command()
@click.argument('input_file', type=click.Path(exists=True))
@click.argument('output_file', type=click.Path())
def main(input_file, output_file):
    """Convert a Nexus HDF5 file to Parquet format."""
    convert_nexus_to_parquet(input_file, output_file)
    click.echo(f"Converted {input_file} to {output_file}")

if __name__ == '__main__':
    main()