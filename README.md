# Chibi

Chibi is a Gemini-powered command-line assistant written in Python. Type a
message to chat with Gemini; type `exit` to end the conversation.

## Installation

Create and activate a virtual environment, then install the project dependencies:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Configuration

Create a file named `.env` in the project root and add your Gemini API key and
model name:

```dotenv
API_KEY=your_api_key_here
MODEL_NAME=gemini-3.6-flash
```

Replace `your_api_key_here` with your own API key. Do not share or commit your
real key. `.env` is excluded from Git. If `MODEL_NAME` is omitted, Chibi uses
`gemini-3.6-flash`. Check that the model name is supported by the Gemini API
before making a real request.

## Usage

From the project root, run:

```powershell
python -m app.main
```

Enter a message when prompted. Type `exit` to quit.

## Testing

Run the test suite with pytest:

```powershell
python -m pytest
```

Run the tests and display coverage for the `app` code:

```powershell
python -m pytest --cov=app --cov-report=term-missing
```
