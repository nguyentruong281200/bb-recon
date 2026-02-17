# Intigriti Recon Tool

A Python-based reconnaissance tool for bug bounty hunters using the Intigriti platform.

## Features

- Search for bug bounty programs
- Get detailed program information
- List open bounties
- Submit vulnerability reports
- Track report status

## Installation

```bash
pip install -r requirements.txt
```

## Usage

```bash
python recon_tool.py --search "web application"
python recon_tool.py --program <program_id>
python recon_tool.py --bounties
python recon_tool.py --bounty <bounty_id>
python recon_tool.py --reports
python recon_tool.py --status <report_id>
```

## Configuration

Create a `.env` file with your Intigriti API credentials:

```
INTIGRITI_API_KEY=your_api_key_here
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Create a Pull Request

## License

MIT License