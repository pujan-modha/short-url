# URL Shortener

A simple URL shortener service built with FastAPI. This service allows you to create short URLs for long web addresses and redirect users to the original URLs when they visit the shortened links.

## Features

- Shorten long URLs into compact 6-character alphanumeric codes
- Automatic deduplication - same URL returns the same short code
- Fast redirection with in-memory Thread-safe LRU cache
- RESTful API with Pydantic validation
- SQLite database for persistence
- Comprehensive test suite
- Docker support

## Installation

### Prerequisites

- Python 3.14 or higher
- uv package manager

### Setup

1. Clone the repository:
   ```bash
   git clone https://github.com/pujan-modha/short-url.git
   cd short-url
   ```

2. Install dependencies using uv:
   ```bash
   uv sync
   ```

## Usage

### Running the Application

Start the FastAPI server:

```bash
uv run uvicorn app.main:app --reload
```

The API will be available at `http://localhost:8000`

### API Documentation

Interactive API documentation is available at `http://localhost:8000/docs` (Swagger UI) and `http://localhost:8000/redoc` (ReDoc).

### API Endpoints

#### POST /create
Create a short URL for a given original URL.

**Request Body:**
```json
{
  "original_url": "https://example.com/very/long/url"
}
```

**Response:**
```json
{
  "original_url": "https://example.com/very/long/url",
  "short_code": "abc123"
}
```

**Example:**
```bash
curl -X POST "http://localhost:8000/create" \
     -H "Content-Type: application/json" \
     -d '{"original_url": "https://example.com/very/long/url"}'
```

#### GET /{short_code}
Redirect to the original URL associated with the short code.

**Example:**
```bash
curl -L "http://localhost:8000/abc123"
```

Returns a 307 redirect to the original URL, or 404 if the short code doesn't exist.

## Development

### Project Structure

```
app/
├── main.py           # FastAPI application and routes
├── config.py         # Settings and configuration
├── db.py             # Database connection and session management
├── db_models.py      # SQLAlchemy models
├── api_models.py     # Pydantic request/response models
├── crud.py           # Database operations
├── services.py       # Business logic
├── utils.py          # Utility functions (short code generation)
├── cache.py          # LRU cache implementation
└── __init__.py
tests/
└── test_short_url.py # Test suite
data/                 # Database files (auto-created)
```

### Configuration

The application uses the following configuration options (via pydantic-settings):

- `DATABASE_URL`: SQLite database URL (default: `sqlite:///./data/urls.db`)
- `TEST_DATABASE_URL`: Test database URL (default: `sqlite:///./data/test.db`)
- `CACHE_SIZE`: LRU cache capacity (default: 100)

Set these via environment variables or `.env` file.

### Running Tests

Execute the test suite:

```bash
uv run pytest
```

## Docker

Build and run with Docker:

```bash
docker build -t short-url .
docker run -p 8000:8000 short-url
```

## Dependencies

- **FastAPI**: Modern, fast web framework for building APIs
- **SQLAlchemy**: SQL toolkit and ORM
- **Pydantic**: Data validation and settings management
- **httpx**: HTTP client (required for testing)
- **uvicorn**: ASGI server
- **pytest**: Testing framework

## License

This project is open source and available under the MIT License.
