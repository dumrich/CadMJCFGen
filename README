# Onshape to MuJoCo Exporter GUI

A simple GUI application for exporting CAD designs from Onshape to MuJoCo format using the `onshape-to-robot` tool.

## Prerequisites

1. **Python 3.7+** installed on your system
2. **Onshape API credentials** (see setup below)

## Onshape API Setup

Before using this tool, you need to set up API access to Onshape:

1. **Create an Onshape Developer Account**:
   - Go to [Onshape Developer Portal](https://dev-portal.onshape.com/)
   - Sign in with your Onshape account
   - Create a new OAuth application

2. **Get API Credentials**:
   - Note down your `Client ID` and `Client Secret`
   - Set the redirect URI (can be `http://localhost` for local use)

3. **Configure Environment Variables**:
   Create a `.env` file in the project root with your credentials:
   ```
   ONSHAPE_CLIENT_ID=your_client_id_here
   ONSHAPE_CLIENT_SECRET=your_client_secret_here
   ```

4. **Alternative Configuration**:
   You can also configure credentials using the `onshape-to-robot` configuration files as described in their documentation.

## Installation & Setup

### Automatic Setup (Recommended)

1. Clone or download this repository
2. Make sure you have your Onshape API credentials configured (see above)
3. Run the setup script:
   ```bash
   ./run.sh
   ```

The script will automatically:
- Create a virtual environment
- Install all required dependencies
- Launch the GUI application

### Manual Setup

1. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Run the application:
   ```bash
   python src/src.py
   ```

## Usage

1. **Launch the application** using `./run.sh` or manually
2. **Enter your Onshape Document ID** in the text field
   - You can find this in the Onshape URL: `https://cad.onshape.com/documents/{DOCUMENT_ID}/...`
3. **Click "Export to MuJoCo"** to start the conversion
4. **Check the output** - exported files will be saved in the current directory

## Output Location

The exported MuJoCo files are typically saved to:
- Current working directory
- A subdirectory created by `onshape-to-robot`

Check the console output or the tool's documentation for exact output paths.

## Troubleshooting

### Common Issues

1. **"Authentication failed"**:
   - Verify your Onshape API credentials are correct
   - Check that your `.env` file is properly configured

2. **"Command not found: onshape-to-robot"**:
   - Ensure `onshape-to-robot` is properly installed
   - Try reinstalling with `pip install onshape-to-robot`

3. **"Export failed"**:
   - Verify the Document ID is correct
   - Ensure the Onshape document is public or you have access
   - Check that the document contains a valid robot assembly

### Getting Help

- Check the [onshape-to-robot documentation](https://github.com/Rhoban/onshape-to-robot)
- Verify Onshape API documentation for authentication issues
- Ensure your Onshape document is properly structured for robot export

## Dependencies

- `onshape-to-robot` - Main conversion tool
- `python-dotenv` - Environment variable loading
- Standard Python libraries (tkinter, json, subprocess)

## License

This project is provided as-is for educational and research purposes.