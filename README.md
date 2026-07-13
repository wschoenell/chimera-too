# Too

Chimera controller for target-of-opportunity rapid follow-up observations.

This is a plugin for the [Chimera observatory control system](https://github.com/astroufsc/chimera).

The `TargetOfOpportunity` controller listens to the
[GCN/TAN](https://gcn.gsfc.nasa.gov/) VOEvent stream for transient alerts
(e.g. GRBs). For each alert it checks observability (altitude, Moon
distance, and Galactic extinction from the SFD dust maps) and, if the
target is observable, points the telescope and runs a predefined exposure
sequence. Incoming VOEvents are also archived to disk as raw XML and
rendered HTML.

## Installation

```bash
pip install -U chimera_too
```

Or install from source:

```bash
pip install -U git+https://github.com/astroufsc/chimera-too.git
```

The extinction check needs the Schlegel, Finkbeiner & Davis (1998) dust
maps in `src/chimera_too/data/`. They can be downloaded with the
`wget_dustmaps.sh` script in that directory.

## Configuration Example

Add the following to your `chimera.config` file:

```yaml
controllers:
    - name: too
      type: TargetOfOpportunity
      telescope: /Telescope/0
      camera: /Camera/0
      filterwheel: /FilterWheel/0
      gcn-server: 68.169.57.253:8099
      gcn-events_dir: ~/data/gcn_test/
      gcn-www: http://localhost/
      obs-min_alt: -999
      obs-ebv_max: 999
      obs-min_moondist: 10
      obs-sequence: ~/.chimera/grb_sequence.json
```

The exposure sequence file (`obs-sequence`) is a JSON list of image
requests, for example (see `docs/grb_sequence.json`):

```json
[
  {"exptime": 10, "filter": "B"},
  {"exptime": 10, "filter": "V"},
  {"exptime": 10, "filter": "R"}
]
```


## Development

### Setup Development Environment

```bash
# Clone the repository
git clone https://github.com/astroufsc/chimera-too.git
cd chimera-too

# Install dependencies
uv sync

# Install pre-commit hooks
uv run pre-commit install --install-hooks
```

### Running Tests

```bash
uv run pytest
```

### Code Quality

This project uses:
- [Ruff](https://docs.astral.sh/ruff/) for linting and formatting
- [pre-commit](https://pre-commit.com/) for automated checks

```bash
# Run linter
uv run ruff check

# Run formatter
uv run ruff format

# Run all pre-commit hooks
uv run pre-commit run --all-files
```

## License

GPL-2.0-or-later

## Contact

For more information, contact us on chimera's discussion list:
https://groups.google.com/forum/#!forum/chimera-discuss

Bug reports and patches are welcome and can be sent over our GitHub page:
https://github.com/astroufsc/chimera-too
